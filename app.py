from http.server import BaseHTTPRequestHandler, HTTPServer

# Данные о товарах (имитация базы данных)
PRODUCTS = [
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
                # Читаем шаблон главной страницы
                with open('templates/index.html', 'r', encoding='utf-8') as file:
                    content = file.read()

                cards_html = ""
                for product in PRODUCTS:
                    card = f"""
                    <div class="col-md-4 mb-4">
                        <div class="card h-100 border-0 shadow-sm">
                            <div class="card-body">
                                <h5 class="card-title">{product['name']}</h5>
                                <h3 class="text-primary font-weight-bold">\${product['price']}</h3>
                                <p class="text-muted small">{product['description']}</p>
                                <button class="btn btn-outline-primary w-100">Купить</button>
                            </div>
                        </div>
                    </div>
                    """
                    cards_html += card


                content = content.replace('{% for product in products %}', '')
                content = content.replace('{% endfor %}', '')
                content = content.replace('{{ product.name }}', '')  # На случай, если останется
                content = content.replace('{{ product.price }}', '')
                content = content.replace('{{ product.description }}', '')

                content = content.replace('<div class="row">', f'<div class="row">{cards_html}')

                self.wfile.write(content.encode('utf-8'))

            else:
                with open('templates/contacts.html', 'r', encoding='utf-8') as file:
                    content = file.read()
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
