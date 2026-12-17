from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Хранилище данных в виде списка словарей
books = [
    {"id": 1, "title": "1984", "author": "Джордж Оруэлл", "year": 1949, "genre": "Антиутопия"},
    {"id": 2, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "year": 1967, "genre": "Роман"},
    {"id": 3, "title": "Преступление и наказание", "author": "Фёдор Достоевский", "year": 1866, "genre": "Классика"}
]

next_id = 4


@app.route("/")
def index():
    query = request.args.get("q", "").strip()
    if query:
        filtered_books = [b for b in books if query.lower() in b["title"].lower()]
    else:
        filtered_books = books
    return render_template("index.html", books=filtered_books, query=query)


@app.route("/add", methods=["GET", "POST"])
def add_book():
    global next_id
    if request.method == "POST":
        title = request.form.get("title")
        author = request.form.get("author")
        year = request.form.get("year")
        genre = request.form.get("genre")
        
        new_book = {
            "id": next_id,
            "title": title,
            "author": author,
            "year": int(year) if year and year.isdigit() else 2024,
            "genre": genre
        }
        books.append(new_book)
        next_id += 1
        return redirect(url_for("index"))
    
    return render_template("add.html")


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit_book(book_id):
    book = next((b for b in books if b["id"] == book_id), None)
    if not book:
        return "Книга не найдена", 404

    if request.method == "POST":
        book["title"] = request.form.get("title")
        book["author"] = request.form.get("author")
        book["year"] = int(request.form.get("year", book["year"]))
        book["genre"] = request.form.get("genre")
        return redirect(url_for("index"))

    return render_template("edit.html", book=book)


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete_book(book_id):
    global books
    books = [b for b in books if b["id"] != book_id]
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
