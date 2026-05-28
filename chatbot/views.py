from django.shortcuts import render, redirect
from .forms import DocumentForm
from .models import Document
from .rag import process_pdf
from .rag import ask_question
from .models import ChatMessage



def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():
            document = form.save()
            process_pdf(document.file.path)
            return redirect('upload_document')

    else:
        form = DocumentForm()

    documents = Document.objects.all()

    context = {
        'form': form,
        'documents': documents
    }

    return render(request, 'chatbot/upload.html', context)


def chat_view(request):

    answer = None

    if request.method == 'POST':

        question = request.POST.get('question')

        answer = ask_question(question)

        ChatMessage.objects.create(
            question=question,
            answer=answer
        )

    return render(request, 'chatbot/chat.html', {
        'answer': answer
    })

