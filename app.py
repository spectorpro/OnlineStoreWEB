from http.server import BaseHTTPRequestHandler, HTTPServer

PRODUCTS = [
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
    {"name": "Товар 1", "price": 100,
     "description": "10 users included, 2 GB of storage, Email support, Help center access"},
]


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()

        try:
            if self.path == '/':
                template_file = 'templates/index.html'
                page_title = "Главная"

            elif self.path == '/category':
                template_file = 'templates/category.html'
                page_title = "Категория 1"

            elif self.path == '/contacts':
                with open('templates/contacts.html', 'r', encoding='utf-8') as file:
                    self.wfile.write(file.read().encode('utf-8'))
                return

            else:
                raise FileNotFoundError

            with open(template_file, 'r', encoding='utf-8') as file:
                content = file.read()


            cards_html = ""
            for product in PRODUCTS:
                card = f"""
                <div class="col-md-4 mb-4">
                    <div class="product-card p-3">
                        <h4 class="product-title">{product['name']}</h4>
                        <h3 class="product-price">\${product['price']}</h3>
                        <p class="product-desc">{product['description']}</p>
                        <button class="btn buy-btn">Купить</button>
                    </div>
                </div>
                """
                cards_html += card


            insert_point = '<div class="row justify-content-center">'
            if insert_point in content:
                content = content.replace(insert_point, f'{insert_point}{cards_html}')

            self.wfile.write(content.encode('utf-8'))

        except FileNotFoundError:
            self.send_error(404)
            try:
                with open('templates/404.html', 'r', encoding='utf-8') as file:
                    self.wfile.write(file.read().encode('utf-8'))
            except:
                pass
        except Exception as e:
            self.send_error(500)
            try:
                with open('templates/500.html', 'r', encoding='utf-8') as file:
                    self.wfile.write(file.read().encode('utf-8'))
            except:
                pass

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        print("Полученные данные:", post_data.decode('utf-8'))

        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        response = f"Данные получены: {post_data.decode('utf-8')}"
        self.wfile.write(response.encode('utf-8'))


def run(server_class=HTTPServer, handler_class=SimpleHTTPRequestHandler, port=8000):
    server_address = ('', port)
    httpd = server_class(server_address, handler_class)
    print(f'Сервер запущен на порту {port}')
    httpd.serve_forever()


if __name__ == '__main__':
    run()
