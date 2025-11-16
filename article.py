class Article:
    def __init__(self, author, magazine, title):
        from author import Author
        from magazine import Magazine
        
        if not isinstance(author, Author):
            raise Exception("Author must be of type Author")
        if not isinstance(magazine, Magazine):
            raise Exception("Magazine must be of type Magazine")
        if not isinstance(title, str):
            raise Exception("Title must be of type str")
        if not (5 <= len(title) <= 50):
            raise Exception("Title must be between 5 and 50 characters, inclusive")
        
        self._title = title
        self._author = author
        self._magazine = magazine
        
        author._articles.append(self)
        magazine._articles.append(self)

    @property
    def title(self):
        return self._title
    
    @title.setter
    def title(self, value):
        if hasattr(self, '_title'):
            raise Exception("Title cannot be changed after initialization")
        self._title = value

    @property
    def author(self):
        return self._author
    
    @author.setter
    def author(self, value):
        from author import Author
        if not isinstance(value, Author):
            raise Exception("Author must be of type Author")
        self._author = value

    @property
    def magazine(self):
        return self._magazine
    
    @magazine.setter
    def magazine(self, value):
        from magazine import Magazine
        if not isinstance(value, Magazine):
            raise Exception("Magazine must be of type Magazine")
        self._magazine = value


if __name__ == "__main__":
    from author import Author
    from magazine import Magazine
    
    print("\n Article test")
    author1 = Author("Prince")
    mag1 = Magazine("Magazine")
    
    article1 = Article(author1, mag1, "The Awesome")
    print(f"Created article: {article1.title}")
    print(f"Article author: {article1.author.name}")
    print(f"Article magazine: {article1.magazine.name}")
    
    mag2 = Magazine("Cooking")
    article1.magazine = mag2
    print(f"Changed article magazine to: {article1.magazine.name}")
    
    author2 = Author("Millie")
    article1.author = author2
    print(f"Changed article author to: {article1.author.name}")
    
    try:
        article1.title = "New Title"
    except Exception as e:
        print(f"Cannot change article title: {e}")
    
    print("success")