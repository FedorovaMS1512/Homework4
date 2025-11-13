import csv
import json


with open('files/users.json', encoding='utf8') as file_users:
    list_users = json.load(file_users)
    if not isinstance(list_users, list):
        raise RuntimeError('File users.json not list')


    result_user = []

    for user in list_users:
        result_user.append({
            "name": user['name'],
            "gender": user['gender'],
            "address": user['address'],
            "age": user['age'],
            "books": []
        })

with open('files/books.csv', encoding='utf8', newline='') as file_books:
    list_books = csv.reader(file_books)
    header = next(list_books, None)
    if header is None:
        raise RuntimeError('File books.csv is empty')

    title_index = header.index('Title')
    author_index = header.index('Author')
    pages_index = header.index('Pages')
    genre_index = header.index('Genre')

    count_user = len(result_user)

    for i, row in enumerate(list_books):
        title = row[title_index]
        author = row[author_index]
        pages = int(row[pages_index])
        genre = row[genre_index]

        result_user[i%count_user]['books'].append({
            'title': title,
            'author': author,
            'pages': pages,
            'genre': genre
        })

data = {'user': result_user}
with open('result.json', 'w', encoding='utf8') as file_result:
    json.dump(data, file_result, ensure_ascii=False, indent=4)









