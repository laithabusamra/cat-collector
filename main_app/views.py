from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.views.generic import ListView, DetailView
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Cat, Toy
from .forms import FeedingForm
#for sending text-based responses

class Home(LoginView):
    template_name = 'home.html'


def about(request):
    return render(request, 'about.html')


# Cat's data type
# class Cat:
#   def __init__(self, name, breed, description, age):
#     self.name = name
#     self.breed = breed
#     self.description = description
#     self.age = age

# # Let's create a list of Cat instances
# cats = [
#   Cat('Lolo', 'tabby', 'Kinda rude', 3),
#   Cat('Sachi', 'tortoiseshell', 'Looks like a turtle', 0),
#   Cat('Facny', 'bombay', 'Happy fluff ball', 4),
#   Cat('Bonk', 'selkirk rex', 'Meows loadly', 6)
# ]
@login_required
def cat_index(request):
   #lets render the cats/index.html template with the cat data
   #cats = Cat.objects.all() # this will take the data from sql
   cats = Cat.objects.filter(user=request.user)
   #cats = request.user.cat_set.all()
   return render(request, 'cats/index.html', {'cats': cats})
@login_required
def cat_detail(request, cat_id):
    cat = Cat.objects.get(id=cat_id)
    #toys = Toy.objects.all()
    toys_cat_dosent_have = Toy.objects.exclude(id__in = cat.toys.all().values_list('id'))
    # instans FeedingForm to be render in the twmplate
    feeding_form = FeedingForm()
    return render(request,'cats/detail.html', {
        'cat': cat,
        'feeding_form': feeding_form,
        'toys': toys_cat_dosent_have
        })

class CatCreate(LoginRequiredMixin,CreateView):
  model = Cat
  fields = ['name', 'breed', 'description', 'age']
  # success_url = '/cats/'

  # Let's use a inherited method
  # which will be called when a
  # valid cat form is submitted
  def form_valid(self, form):
    # To access the currently logged in user, we can use:
    # self.request.user
    # 
    # To access the new instance of the cat from the form
    # form.instance

    form.instance.user = self.request.user

    # Now let's have the CreateView class do its normal job and take over
    return super().form_valid(form)

class CatUpdate(LoginRequiredMixin,UpdateView):
    model = Cat
    fields = ['breed', 'description', 'age']

class CatDelete(LoginRequiredMixin,DeleteView):
    model = Cat
    success_url = '/cats/'
@login_required
def add_feeding(request, cat_id):
    # create modelform instance ussing the data in the request.POST
    form = FeedingForm(request.POST)
    #validate the form
    if form.is_valid():
        # lets not save the form to the database just yet
        #lets first assign the cat.id to it
        new_feeding = form.save(commit=False)
        new_feeding.cat_id = cat_id
        new_feeding.save()

    return redirect('cat-detail', cat_id=cat_id)

class ToyCreate(LoginRequiredMixin,CreateView):
    model= Toy
    fields= '__all__'

class ToyList(LoginRequiredMixin,ListView):
    model = Toy


class ToyDetail(LoginRequiredMixin,DetailView):
    model = Toy

class ToyUpdate(LoginRequiredMixin,UpdateView):
    model= Toy
    fields= ['name', 'color']

class ToyDelete(LoginRequiredMixin,DeleteView):
    model = Toy
    success_url= '/toys/'
@login_required
def associate_toy(request, cat_id, toy_id):
    Cat.objects.get(id=cat_id).toys.add(toy_id)
    return redirect('cat-detail', cat_id=cat_id)
@login_required
def remove_toy(request, cat_id, toy_id):
    Cat.objects.get(id=cat_id).toys.remove(toy_id)
    return redirect('cat-detail', cat_id=cat_id)

def signup(request):
  error_message = ''

  if request.method == 'POST':
    # We need to create a `user` from the FORM Object
    # This FORM Object should include the data from the browser
    form = UserCreationForm(request.POST)

    if form.is_valid():
      # If the form data is valid
      # then let's save it to the DB
      user = form.save()

      # Let's login the user after creating them
      login(request, user)

      # Let's send the user somewhere
      return redirect('cat-index')
  else:
    error_message = 'Invalid sign up - try again!'

  # For a GET Request and also for a bad POST Request
  # Let's render the signup.html page with an empty form
  form = UserCreationForm()
  return render(
    request,
    'signup.html',
    { 'form': form, 'error_message': error_message }
  )