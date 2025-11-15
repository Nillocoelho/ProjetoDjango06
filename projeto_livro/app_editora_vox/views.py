from django.core.paginator import Paginator
from django.shortcuts import render

from .models import Livro


def lista_livros(request):
	"""Renderiza a listagem de livros com paginacao simples."""
	queryset = Livro.objects.select_related('editora').order_by('titulo')
	paginator = Paginator(queryset, 10)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	context = {
		'page_obj': page_obj,
	}
	return render(request, 'app_editora_vox/livro_list.html', context)
