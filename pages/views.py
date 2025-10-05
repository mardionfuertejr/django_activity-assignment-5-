from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import CommentForm

def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = post.comment_set.all()
    form = CommentForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.save()
        return redirect('post_detail', pk=post.pk)

    return render(request, 'pages/post_detail.html', {'post': post, 'comments': comments, 'form': form})
