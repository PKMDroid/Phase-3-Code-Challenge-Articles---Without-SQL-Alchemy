class Author:
    def __init__(self, name):
        if not isinstance(name, str):
            raise Exception("Name must be of type str")
        if len(name) == 0:
            raise Exception("Name must be longer than 0 characters")
        self._name = name
        self._articles = []

    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, value):
        if hasattr(self, '_name'):
            raise Exception("Name cannot be changed after initialization")
        self._name = value

    def articles(self):
        return self._articles

    def magazines(self):
        return list(set(article.magazine for article in self._articles))

    def add_article(self, magazine, title):
        from article import Article
        article = Article(self, magazine, title)
        return article

    def topic_areas(self):
        if not self._articles:
            return None
        return list(set(article.magazine.category for article in self._articles))


if __name__ == "__main__":
    from magazine import Magazine
    from article import Article
    
    print(" Author test ")
    author1 = Author(" Prince ")
    print(f"Created author: {author1.name}")
    
    mag1 = Magazine("magazine")
    mag2 = Magazine("Cooking")
    
    article1 = Article(author1, mag1, "The Awesome")
    article2 = Article(author1, mag2, "Cook guide")
    
    print(f"Author articles: {len(author1.articles())} articles")
    print(f"Author magazines: {[m.name for m in author1.magazines()]}")
    print(f"Author topic areas: {author1.topic_areas()}")
    
    new_article = author1.add_article(mag1, "Advanced Tips")
    print(f"Added new article: {new_article.title}")
    print(f"Author now has {len(author1.articles())} articles")
    
    try:
        author1.name = " Millie "
    except Exception as e:
        print(f"Cannot change author name: {e}")
    
    print("success")