from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader

from .models import Question,Choice
from .models import Author,Book
from django.shortcuts import get_object_or_404,render,redirect
from django.db.models import F
from django.urls import reverse
from django.views import generic
from django.utils import timezone
from .forms import NameForm
from .forms import ContactForm
from .forms import AuthorForm
from django.core.mail import send_mail
from django.views.generic.edit import FormView




## def index(request):
##     return HttpResponse("Hello,World! ;You are at the polls index.")
## how to run this?:http://localhost:8000/polls/

# def index(request):
#     latest_question_list=Question.objects.order_by("-pub_date")[:5]
#     template=loader.get_template("polls/index.html")
    ## output=",".join([q.question_text for q in latest_question_list])
    # context={"latest_question_list":latest_question_list}
    ## return HttpResponse(output)
    # return HttpResponse(template.render(context,request))
    ## return render(request,"polls/index.html",context)

## Next, we’re going to remove our old index, detail, and results views and use Django’s generic views instead.
##To do so, open the polls/views.py file and change it like so:

class IndexView(generic.ListView):
    template_name="polls/index.html"
    context_object_name="latest_question_list"

    def get_queryset(self):
        """Return the last five published questions(Not published those set to be published in the future)."""
        # return Question.objects.order_by("pub_date")[:5]
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5] #lte=less than or equal to

# def detail(request,question_id):
    ## return HttpResponse(f"You're looking at question {question_id}")
    ##try:
    ##     question=Question.objects.get(pk=question_id)
    ## except Question.DoesNotExist:
    ##     raise Http404("Question does not exist")
    # question = get_object_or_404(Question,id=question_id)
    # return render(request,"polls/detail.html",{"question":question})

class DetailView(generic.DetailView):
    model=Question
    template_name="polls/detail.html"

    def get_queryset(self):
        """
        Excludes any questions that aren't published yet.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())

## def results(request,question_id):
    ## return HttpResponse(f"You're looking at the results of question {question_id}.")

# def results(request, question_id):
#     question=get_object_or_404(Question,pk=question_id)
#     return render(request,"polls/results.html",{"question":question})

class ResultView(generic.DetailView):
    model=Question
    template_name="polls/results.html"

## def vote(request,question_id):
##     return HttpResponse(f"You're voting on question {question_id}.")
def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(
            request,
            "polls/detail.html",
            {
                "question": question,
                "error_message": "You didn't select a choice.",
            },
        )
    else:
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        ## Always return an HttpResponseRedirect after successfully dealing
        ## with POST data. This prevents data from being posted twice if a
        ## user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))

## def results(request, question_id):
##     question=get_object_or_404(Question,pk=question_id)
##     return render(request,"polls/results.html",{"question":question})

# new models
# def author_detail(request, author_id):
#     author = get_object_or_404(Author, pk=author_id)
#     return render(request, "polls/author_detail.html", {"author": author})

class AuthorDetailView(generic.DetailView):
    model=Author
    template_name="polls/author_detail.html"

class AuthorListView(generic.ListView):
    model = Author
    template_name = "polls/authors.html"
    context_object_name = "authors"

##form's view start:
def get_form(request):  #(may have an error)
    # if this is a POST request we need to process the form data
    if request.method=="POST":
        # create a form instance and populate it with data from the request:
        form=NameForm(request.POST)
        # check whether it's valid:
        if form.is_valid():
            # process the data in form.cleaned_data as required
            #...
            # redirect to a new URL:
            your_name=form.cleaned_data["your_name"]
            return HttpResponseRedirect("/thanks/")
    # if a GET (or any other method) we'll create a blank form
    else:
        form=NameForm()
    return render(request,"polls/name.html",{"form":form})

#this view only for simple form...for example!(may have an error...)
def get_name(request):
        if request.method=="POST":
            form=ContactForm(request.POST)
            if form.is_valid():
                your_name = form.cleaned_data["your_name"]
                subject = form.cleaned_data["subject"]
                message = form.cleaned_data["message"]
                sender = form.cleaned_data["sender"]
                recipients = ["info@example.com"]
                return HttpResponseRedirect("/thanks/")

        else:
            form=ContactForm()
        return render(request,"polls/name.html",{"form":form})

##used in all form...
def thanks(request):
    return render(request,"polls/thanks.html")

##this view form actual Author's from...
class AuthorCreateView(FormView):
    template_name = "polls/author_form.html"
    # fields="__all__"
    # fields=["your_name","email","password","books"]
    success_url="/polls/thanks/"
    form_class=AuthorForm
    # context_object_name="author"

    def form_valid(self,form):
        author,created=Author.objects.get_or_create(
            name=form.cleaned_data["your_name"],
            email=form.cleaned_data["sender"],
            publications=form.cleaned_data["books"],

            # defaults={
            #     # "email":form.cleaned_data["sender"],
            #     "password":form.cleaned_data["password"],
            #     "books":form.cleaned_data["books"],
        )

        book,created=Book.objects.get_or_create(
            author=author,
            title=form.cleaned_data["books"],
            pub_date=timezone.now(),
            # defaults={
            #     "author":author,
            #     "title":form.cleaned_data["books"],
            # }
        )
        return super().form_valid(form)

def edit_author(request,pk):
    # print(request, "$$$$$$$$$$$$$$$$$$$$$")
    # print(request.POST, "$$$$$$$$$$$$$$$$$$$$$")
    author=get_object_or_404(Author,pk=pk)

    if request.method=="POST":
        form=AuthorForm(request.POST)

        if form.is_valid():

            # if form.has_changed():
                author.name=form.cleaned_data["your_name"]
                author.email=form.cleaned_data["sender"]
                author.publications=form.cleaned_data["books"]
                author.save()
                # print("Value updated in DB")

                Book.objects.get_or_create(
                author=author,
                title=form.cleaned_data["books"],
                defaults={"pub_date": timezone.now()},
        )
        # return redirect("polls:author-detail",pk=author.pk)
        return redirect("polls:thanks")

    else:
        form=AuthorForm(initial={
                "your_name":author.name,
                "sender":author.email,
                "books":author.publications,
        })

    return render(request,"polls/author_form.html",{"form":form})

















