from fastapi import FastAPI,Body

app = FastAPI()

BOOKS=[{'title':'Title One','author':'Author One','category':'science'},
       {'title':'Title Two','author':'Author Two','category':'Geography'},
       {'title':'Title Three','author':'Author Three','category':'History'},
       {'title':'Title Three','author':'Author Three','category':'Telugu'},
       {'title':'Title Four','author':'Author Four','category':'Hindi'},
       {'title':'Title Five','author':'Author Five','category':'English'},
       {'title':'Title Six','author':'Author Two','category':'Physics'}
       ]


@app.get("/books")
def first_api():
    return BOOKS

#FastAPI Assignment
# Assignment

# Here is your opportunity to keep learning!

# 1. Create a new API Endpoint that can fetch all books from a specific author using either Path Parameters or Query Parameters.

# Solution in next video       
#By using query parameters
@app.get("/books/getBooksByAuthor/")
async def getBooksByAuthor(Author: str):
    BooksList=[]
    for i in range(len(BOOKS)):
        if BOOKS[i].get('author').casefold()==Author.casefold():
            BooksList.append(BOOKS[i])
    return BooksList

@app.get("/books/{dynamic_param}")
def getBooksByTitle(dynamic_param: str):
    BooksList=[]
    for book in BOOKS:
        if book.get('title').casefold()==dynamic_param.casefold():
            BooksList.append(book)
    return BooksList
        
@app.get("/books/{dynamic_param}/")
def selectBookByAuthorAndCategory(dynamic_param: str,category: str):
    BooksList=[]
    for book in BOOKS:
        if book['author'].casefold()==dynamic_param.casefold()\
        and book['category'].casefold()==category.casefold():
            BooksList.append(book)
    return BooksList
    # return {'current book':dynamic_param}
    
#Query Parameter
@app.get("/books/")
async def booksByCategory(category: str):
    BooksList=[]
    for book in BOOKS:
        if category.casefold()==book.get('category').casefold():
            BooksList.append(book)
    return BooksList
#Post request
@app.post("/books/addbook/")
async def addBook(new_book=Body()):
    BOOKS.append(new_book)
    return BOOKS

#PUT request

@app.put("/books/update_book")
async def update_book(updatedBook=Body()):
    for book in BOOKS:
        if book.get('title').casefold()==updatedBook.get('title').casefold():
            book['author']=updatedBook.get('author')
            book['category']=updatedBook.get('category')
    return BOOKS

#Delete Request

@app.delete("/books/delete_book/{book_title}")

async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold()==book_title.casefold():
            BOOKS.pop(i)
            break
    return BOOKS        


    