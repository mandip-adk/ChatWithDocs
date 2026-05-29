
from django.shortcuts import render, redirect
from django.http import JsonResponse

from .forms import DocumentForm
from .rag import process_pdf
from .rag import ask_question

import shutil
import os


def upload_document(request):

    if request.method == 'POST':

        # Clear old uploaded file
        uploaded_file = request.session.get('uploaded_file')

        if uploaded_file and os.path.exists(uploaded_file):
            os.remove(uploaded_file)

        # Delete old FAISS index
        if os.path.exists("faiss_index"):
            shutil.rmtree("faiss_index")

        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():

            uploaded_file = request.FILES['file']

            # Create temp folder
            os.makedirs("temp", exist_ok=True)

            # Save temporary file
            file_path = os.path.join(
                "temp",
                uploaded_file.name
            )

            with open(file_path, 'wb+') as destination:

                for chunk in uploaded_file.chunks():
                    destination.write(chunk)

            # Process PDF
            process_pdf(file_path)

            # Save temp file path in session
            request.session['uploaded_file'] = file_path

            return redirect('chat')

    else:
        form = DocumentForm()

    return render(request, 'chatbot/upload.html', {
        'form': form
    })


def chat_view(request):

    return render(request, 'chatbot/chat.html')


def chat_api(request):

    if request.method == 'POST':

        try:

            question = request.POST.get('question')

            result = ask_question(question)

            return JsonResponse({
                'question': question,
                'answer': result['answer'],
                'sources': result['sources']
            })

        except Exception as e:

            return JsonResponse({
                'error': str(e)
            }, status=500)

    return JsonResponse({
        'error': 'Invalid request'
    }, status=400)


def clear_session(request):

    # Delete uploaded file
    uploaded_file = request.session.get('uploaded_file')

    if uploaded_file and os.path.exists(uploaded_file):
        os.remove(uploaded_file)

    # Delete FAISS index
    if os.path.exists("faiss_index"):
        shutil.rmtree("faiss_index")

    # Delete temp folder
    if os.path.exists("temp"):
        shutil.rmtree("temp")

    # Flush session
    request.session.flush()

    return JsonResponse({
        "status": "cleared"
    })


