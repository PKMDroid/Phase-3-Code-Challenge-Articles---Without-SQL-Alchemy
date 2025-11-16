class Magazine:
    _all_magazines = []

    def __init__(self, name, category):
        self.name = name
        self.category = category
        self._articles = []
        Magazine._all_magazines.append(self)

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise Exception("Name must be of type str")
        if not (2 <= len(value) <= 16):
            raise Exception("Name must be between 2 and 16 characters, inclusive")
        self._name = value

    @property
    def category(self):
        return self._category
    
    @category.setter
    def category(self, value):
        if not isinstance(value, str):
            raise Exception("Category must be of type str")
        if len(value) == 0:
            raise Exception("Category must be longer than 0 characters")
        self._category = value

    def articles(self):
        return self._articles

    def contributors(self):
        return list(set(article.author for article in self._articles))

    def article_titles(self):
        if not self._articles:
            return None
        return [article.title for article in self._articles]

    def contributing_authors(self):
        if not self._articles:
            return None
        
        author_counts = {}
        for article in self._articles:
            author = article.author
            author_counts[author] = author_counts.get(author, 0) + 1
        
        contributing = [author for author, count in author_counts.items() if count > 2]
        return contributing if contributing else None

    @classmethod
    def top_publisher(cls):
        if not cls._all_magazines:
            return None
        
        magazines_with_articles = [mag for mag in cls._all_magazines if mag._articles]
        if not magazines_with_articles:
            return None
        
        return max(magazines_with_articles, key=lambda mag: len(mag._articles))


if __name__ == "__main__":
    from author import Author
    from article import Article
    
    print("\n Magazine test")
    mag1 = Magazine("The Awesome")
    print(f"Created magazine: {mag1.name}, Category: {mag1.category}")
    
    author1 = Author(" Prince ")
    author2 = Author(" Millie ")
    
    article1 = Article(author1, mag1, "The Awesome")
    article2 = Article(author2, mag2, "Cook guide")
    
    print(f"Magazine articles: {mag1.article_titles()}")
    print(f"Magazine contributors: {[a.name for a in mag1.contributors()]}")
    print(f"Contributing authors (>2 articles): {[a.name for a in mag1.contributing_authors()] if mag1.contributing_authors() else 'None'}")
    
    mag1.name = "The Awesome"
    print(f"Changed magazine name to: {mag1.name}")
    
    mag2 = Magazine("Cooking")
    article5 = Article(author2, mag2, "Quick Recipes")
    
    top_mag = Magazine.top_publisher()
    print(f"Top publisher: {top_mag.name} with {len(top_mag.articles())} articles")
    
    print("success")