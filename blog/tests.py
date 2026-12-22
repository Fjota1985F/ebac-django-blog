import factory
import pytest
from .models import Post


class PostFactory(factory.django.DjangoModelFactory):
    class Meta:
        model = Post

    title = factory.Sequence(lambda n: f'Artigo {n}')
    content = 'Texto de exemplo'


@pytest.mark.django_db
def test_rascunho():
    post = PostFactory()
    persisted = Post.objects.get(pk=post.pk)
    assert not persisted.published
    assert str(persisted) == post.title
    assert persisted.content == post.content
    assert persisted.created_at


def test_hello(client):
    response = client.get('/hello/')
    assert response.status_code == 200
    assert response.content == b'Hello World!'


@pytest.mark.django_db
def test_admin(admin_client):
    post = PostFactory()
    response = admin_client.get('/admin/blog/post/')
    assert response.status_code == 200
    assert post.title in response.content.decode()


@pytest.mark.django_db
def test_portfolio(client):
    PostFactory(title='Privado')
    PostFactory(title='Público', published=True)
    pagina = client.get('/').content.decode()
    assert 'Público' in pagina and 'Privado' not in pagina
