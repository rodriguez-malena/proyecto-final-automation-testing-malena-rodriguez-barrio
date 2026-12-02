import requests

from utils.logger import logger


def test_obtener_post(api_url):
    """GET de un post existente: devuelve 200 y el post con la estructura esperada."""
    url = f"{api_url}/posts/1"
    logger.info(f"GET {url}")
    respuesta = requests.get(url)
    logger.info(f"Respuesta: {respuesta.status_code} en {respuesta.elapsed.total_seconds():.2f}s")


    assert respuesta.status_code == 200

    assert "application/json" in respuesta.headers["Content-Type"]

    post = respuesta.json()
    assert {"userId", "id", "title", "body"} <= set(post.keys())

    assert post["id"] == 1
    assert isinstance(post["title"], str) and post["title"] != ""

    assert respuesta.elapsed.total_seconds() < 2


def test_obtener_post_inexistente(api_url):
    """GET de un post que no existe: devuelve 404 y el cuerpo vacío."""
    url = f"{api_url}/posts/99999"
    logger.info(f"GET {url}")
    respuesta = requests.get(url)
    logger.info(f"Respuesta: {respuesta.status_code} en {respuesta.elapsed.total_seconds():.2f}s")

    assert respuesta.status_code == 404

    assert respuesta.json() == {}


def test_crear_post(api_url):
    """POST de un post nuevo: devuelve 201 con los datos enviados y un id generado."""
    url = f"{api_url}/posts"
    nuevo_post = { 
        "title": "Post creado por el framework",
        "body": "Contenido de prueba",
        "userId": 1,
    }
    logger.info(f"POST {url} con {nuevo_post}")
    respuesta = requests.post(url, json=nuevo_post)
    logger.info(f"Respuesta: {respuesta.status_code} en {respuesta.elapsed.total_seconds():.2f}s")

    assert respuesta.status_code == 201

    assert "application/json" in respuesta.headers["Content-Type"]

    post_creado = respuesta.json()
    assert {"id", "title", "body", "userId"} <= set(post_creado.keys())

    assert post_creado["title"] == nuevo_post["title"]
    assert post_creado["body"] == nuevo_post["body"]
    assert post_creado["userId"] == nuevo_post["userId"]
    assert isinstance(post_creado["id"], int)


def test_eliminar_post(api_url):
    """DELETE de un post existente: devuelve 200 y el cuerpo vacío."""
    url = f"{api_url}/posts/1"
    logger.info(f"DELETE {url}")
    respuesta = requests.delete(url)
    logger.info(f"Respuesta: {respuesta.status_code} en {respuesta.elapsed.total_seconds():.2f}s")

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


def test_posts_de_un_usuario(api_url):
    """Encadenamiento de peticiones: Obtiene un usuario y usa su id para pedir sus posts."""
    url_usuario = f"{api_url}/users/1"
    logger.info(f"GET {url_usuario}")
    respuesta_usuario = requests.get(url_usuario)
    logger.info(f"Respuesta: {respuesta_usuario.status_code}")

    assert respuesta_usuario.status_code == 200
    usuario_id = respuesta_usuario.json()["id"]

    url_posts = f"{api_url}/posts"
    logger.info(f"GET {url_posts}?userId={usuario_id}")
    respuesta_posts = requests.get(url_posts, params={"userId": usuario_id})
    logger.info(f"Respuesta: {respuesta_posts.status_code}, {len(respuesta_posts.json())} posts")

    assert respuesta_posts.status_code == 200
    posts = respuesta_posts.json()
    assert isinstance(posts, list) and len(posts) > 0
    assert all(post["userId"] == usuario_id for post in posts)

