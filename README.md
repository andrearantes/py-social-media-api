# py-social-media-api
“Uma API RESTful para uma plataforma de mídia social, desenvolvida com Django e Django REST Framework. Inclui autenticação por token, perfis de usuário, publicações e recursos para seguir outros usuários.”


Social Network API 

API REST criada utilizando Django e Django REST Framework, que utiliza as funcionalidades de uma rede social. A aplicação disponibiliza o cadastro de usuários, gerenciamento de perfis, publicação de posts, curtidas, comentários, buscas e relacionamentos entre usuários (seguir(follow) e deixar de seguir(unfollow)). 


🚀 Tecnologias empregadas 

Python 

Django 

Django REST Framework 

Django REST Framework Token Authentication 

drf-spectacular 

SQLite (ou outro banco configurado no projeto) 


📁 Estrutura do projeto 

O projeto está distribuído em duas aplicações principais: 

users 

Responsável pelo gerenciamento de usuários e relacionamentos. 

Cadastro de usuários. 

Autenticação e logout. 

Gerenciamento de perfil. 

Consulta de perfis públicos. 

Busca de usuários. 

Seguir e deixar de seguir usuários. 

Listagem de seguidores e usuários seguidos. 

posts 

Responsável pelas publicações e interações. 

Criação, listagem, atualização e exclusão de posts. 

Feed com publicações dos usuários seguidos. 

Busca de publicações. 

Curtidas em posts. 

Comentários em publicações. 

Controle de permissões para edição e exclusão. 


⚙️ Configuração 

No arquivo settings.py, inclua as aplicações necessárias ao INSTALLED_APPS: 

python 

INSTALLED_APPS = [ 

    "django.contrib.admin", 

    "django.contrib.auth", 

    "django.contrib.contenttypes", 

    "django.contrib.sessions", 

    "django.contrib.messages", 

    "django.contrib.staticfiles", 

    "rest_framework", 

    "users", 

    "posts", 

    "rest_framework.authtoken", 

    "drf_spectacular", 

] 


Configure a autenticação por token e a geração de documentação da API: 

python 

REST_FRAMEWORK = { 

    "DEFAULT_AUTHENTICATION_CLASSES": [ 

        "rest_framework.authentication.TokenAuthentication", 

    ], 

    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema", 

} 
  

📦 Instalação 

1. Clone o repositório 

bash 

git clone <https://github.com/andrearantes/py-social-media-api> 


2. Entre na pasta do projeto 

bash 

cd <py-social-media-api> 

  

3. Crie um ambiente virtual 

bash 

python -m venv venv 

Ative o ambiente virtual: 

Windows: 

bash 

venv\Scripts\activate 

Linux / macOS: 

bash 

source venv/bin/activate 


4. Instale as dependências 

bash 

pip install django djangorestframework drf-spectacular Pillow 


5. Execute as migrações 

bash 

python manage.py makemigrations 

python manage.py migrate 


6. Crie um superusuário (opcional) 

bash 

python manage.py createsuperuser 


7. Inicie o servidor 

bash 

python manage.py runserver 

A API estará disponível em: 

http://127.0.0.1:8000/ 


🔐 Autenticação 

A API usa autenticação por token através do Django REST Framework. 

Após fazer o login e obter o token, envie-o no cabeçalho das requisições protegidas: 

http 

Authorization: Token SEU_TOKEN 

O token deve ser enviado em todas as requisições que exigem autenticação. 


📌 Endpoints da API 

👤 Usuários e perfis 

Método 

Endpoint 

Descrição 

Autenticação 

POST 

/users/ 

Cadastrar usuário 

Não 

POST 

/logout/ 

Realizar logout 

Sim 

GET 

/profile/ 

Consultar próprio perfil 

Sim 

PUT/PATCH 

/profile/ 

Atualizar próprio perfil 

Sim 

GET 

/users/search/ 

Buscar perfis 

Não 

GET 

/profiles/<username>/ 

Consultar perfil público 

Não 

Exemplo de cadastro: 

json 

{ 

    "username": "usuario", 

    "email": "usuario@email.com", 

    "password": "senha123" 

} 
  

🤝 Seguidores 

Método 

Endpoint 

Descrição 

Autenticação 

POST 

/follow/<username>/ 

Seguir usuário 

Sim 

DELETE 

/follow/<username>/ 

Deixar de seguir 

Sim 

GET 

/following/ 

Listar usuários seguidos 

Sim 

GET 

/followers/ 

Listar seguidores 

Sim 


📝 Publicações 

Método 

Endpoint 

Descrição 

Autenticação 

GET 

/posts/ 

Listar publicações 

Sim 

POST 

/posts/ 

Criar publicação 

Sim 

GET 

/posts/<id>/ 

Consultar publicação 

Sim 

PUT/PATCH 

/posts/<id>/ 

Atualizar publicação 

Sim 

DELETE 

/posts/<id>/ 

Excluir publicação 

Sim 

GET 

/feed/ 

Consultar feed 

Sim 

GET 

/posts/search/?hashtag=django 

Buscar publicações 

Não 

Exemplo de criação de post: 

json 

{ 

    "title": "Minha primeira publicação", 

    "content": "Conhecendo minha nova rede social!" 

} 

O criador da publicação é definido automaticamente com base no usuário autenticado. 


❤️ Curtidas 

Método 

Endpoint 

Descrição 

Autenticação 

POST 

/posts/<post_id>/like/ 

Curtir publicação 

Sim 

DELETE 

/posts/<post_id>/like/ 

Remover curtida 

Sim 

A API bloqueia que um mesmo usuário curta a mesma publicação mais de uma vez. 


💬 Comentários 

Método 

Endpoint 

Descrição 

Autenticação 

GET 

/posts/<post_id>/comments/ 

Listar comentários 

Sim 

POST 

/posts/<post_id>/comments/ 

Criar comentário 

Sim 

GET 

/comments/<id>/ 

Consultar comentário próprio 

Sim 

DELETE 

/comments/<id>/ 

Excluir comentário próprio 

Sim 

Exemplo de comentário: 

json 

{ 

    "content": "Excelente publicação!" 

} 

O autor e a publicação são definidos automaticamente pela API. 


🛡️ Permissões e regras de negócio 

A aplicação emprega algumas regras para proteger os dados dos usuários: 

Somente usuários autenticados podem criar publicações. 

Apenas o autor de uma publicação pode editá-la ou excluí-la. 

Publicações podem ser consultadas por usuários autenticados. 

Cada usuário pode curtir uma publicação apenas uma vez. 

Não é permitido seguir a si mesmo. 

Não é possível criar relacionamentos duplicados de seguidores. 

Os usuários só podem consultar e excluir seus próprios comentários. 

Os dados de autoria são definidos automaticamente pelo usuário autenticado. 


📰 Feed 

O endpoint /feed/ retorna: 

Publicações criadas pelo próprio usuário. 

Publicações criadas pelos usuários que ele segue. 

As publicações são organizadas da mais recente para a mais antiga. 


📚 Documentação da API 

O projeto usa o drf-spectacular para geração de documentação OpenAPI. 

Para habilitar a documentação, adicione ao arquivo principal de URLs: 

python 

from django.urls import path 

from drf_spectacular.views import ( 

    SpectacularAPIView, 

    SpectacularSwaggerView, 

) 

  

urlpatterns = [ 

    path("api/schema/", SpectacularAPIView.as_view(), name="schema"), 

    path( 

        "api/docs/", 

        SpectacularSwaggerView.as_view(url_name="schema"), 

        name="swagger-ui", 

    ), 

] 

Após essa configuração, a documentação estará disponível em: 

Schema OpenAPI: /api/schema/ 

Swagger UI: /api/docs/ 


🧪 Testes 

O projeto tem testes que utilizam APITestCase, disponibilizado pelo Django REST Framework. 

Para executar os testes: 

bash 

python manage.py test 

Os testes verificam, entre outras funcionalidades, o acesso aos endpoints de publicações e seguidores. 


📷 Upload de imagens 

A aplicação permite o envio de imagens: 

Imagens de perfil são armazenadas em profiles/. 

Imagens de publicações são armazenadas em posts/. 

Para trabalhar com imagens, é necessário instalar o Pillow e configurar MEDIA_URL e MEDIA_ROOT no Django. 


👨‍💻 Considerações finais 

Este projeto foi elaborado para demonstrar a construção de uma API REST usando Django REST Framework, utilizando conceitos de autenticação, permissões, relacionamentos entre modelos, serialização de dados, testes automatizados e documentação de endpoints. 

A estrutura possibilita expandir a aplicação com novas funcionalidades e evoluir para uma rede social mais completa. 