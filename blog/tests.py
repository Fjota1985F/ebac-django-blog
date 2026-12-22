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


@pytest.mark.django_db
def test_post_detail_exibe_conteudo_completo_e_respeita_publicacao(client):
    from django.urls import reverse

    body = ' '.join(f'Palavra {i}' for i in range(30)) + ' O final da nota.'
    post = PostFactory(title='Nota de estudo', content=body, published=True)
    draft = PostFactory(title='Rascunho')
    url = reverse('post_detail', args=[post.pk])
    home = client.get('/').content.decode()
    assert url in home and 'O final da nota.' not in home
    response = client.get(url)
    assert response.status_code == 200
    assert 'O final da nota.' in response.content.decode()
    assert client.get(reverse('post_detail', args=[draft.pk])).status_code == 404
    assert client.get(reverse('post_detail', args=[9999])).status_code == 404
