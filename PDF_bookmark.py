import PyPDF2

def get_bookmarks(reader):
    # Универсальный способ получить закладки для разных версий PyPDF2
    outline = getattr(reader, "outline", None)
    if outline is not None:
        if callable(outline):
            return outline()  # вызываем метод
        return outline       # возвращаем список
    outlines = getattr(reader, "outlines", None)
    if outlines is not None:
        return outlines
    return []

def copy_bookmarks(reader, writer, parent=None, bookmarks=None):
    if bookmarks is None:
        bookmarks = get_bookmarks(reader)
    # Если bookmarks всё ещё является методом, вызываем его
    if callable(bookmarks):
        bookmarks = bookmarks()
    # Если bookmarks не итерируемый объект, делаем пустой список
    if not isinstance(bookmarks, (list, tuple)):
        bookmarks = []
    for item in bookmarks:
        if isinstance(item, list):
            copy_bookmarks(reader, writer, parent, item)
        else:
            title = item.title
            page_number = reader.get_destination_page_number(item)
            new_bookmark = writer.add_outline_item(title, page_number, parent=parent)
            if hasattr(item, 'children') and item.children:
                copy_bookmarks(reader, writer, new_bookmark, item.children)

def addPDFBookmark(input_path, output_path, title, page_number):
    reader = PyPDF2.PdfReader(input_path)
    writer = PyPDF2.PdfWriter()

    for page in reader.pages:
        writer.add_page(page)

    # Копируем существующие закладки
    bookmarks = get_bookmarks(reader)
    if bookmarks:
        copy_bookmarks(reader, writer, bookmarks=bookmarks)

    writer.add_outline_item(title, page_number)

    with open(output_path, 'wb') as f:
        writer.write(f)

    print(f'Закладка добавлена и сохранена в {output_path}')

# Пример использования
input_pdf = 'ООП на Python.pdf'  # Входной PDF файл
output_pdf = 'ООП на Python1.pdf'  # Выходной PDF файл
bookmark_title = 'Rock'  # Заголовок закладки
bookmark_page = 500  # Номер страницы для закладки (индексация с 0)

print('Полное имя файла для создания закладки:')
input_pdf = input().strip()
print('Полное имя итогового файла:')
output_pdf = input().strip()
print('Название закладки:')
bookmark_title = input().strip()
print('Номер страницы для закладки:')
bookmark_page = int(input().strip())-1  # Преобразуем к индексации с 0

addPDFBookmark(input_pdf, output_pdf, bookmark_title, bookmark_page)