from django.shortcuts import render,redirect
from django.urls import reverse_lazy, reverse
from .models import Cats, Vet
from .forms import VetForm , CatForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User 


# Create your views here.

def all_cats(request):
    cats = Cats.objects.all()
    return render(request,'cats/cat_list.html',{'cats':cats})

    
@login_required
def create_cats(request):
    if request.method == "POST":
        form = CatForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("cat-list")
    else:
        form = CatForm()
    
    return render(request,'cats/cat_form.html', {"form": form})


@login_required
def cat_details(request,id):
    found_cat = Cats.objects.get(id=id)
    return render(request,'cats/cat_details.html', {'found_cat':found_cat})


@login_required
def cat_update(request,id):
    cat = Cats.objects.get(id=id)
    
    if request.method == "POST":
        form = CatForm(request.POST, instance=cat) 
        if form.is_valid():
            form.save()
            return redirect("cat-list")
    else:
        form = CatForm(instance=cat)
    return render(request, 'cats/cat_form.html', {"form": form, "cat": cat})

@login_required
def cat_delete(request,id):
    Cats.objects.get(id=id).delete()
    return redirect('cat-list')


# vet views

class VetListView(ListView):
    model = Vet
    template_name = 'vet/vet-list.html'
    context_object_name = 'vets'
    
    
class VetDetailView(LoginRequiredMixin,DetailView):
    model = Vet
    template_name = 'vet/vet-details.html'
    context_object_name = 'vet'


class VetCreateView(LoginRequiredMixin,CreateView):
    model = Vet
    template_name = 'vet/vet-form.html'
    form_class = VetForm
    
    def get_success_url(self):
        return reverse('vet-details', kwargs={"pk": self.object.pk})
    
    
class VetUpdateView(LoginRequiredMixin,UpdateView):
    model = Vet
    template_name = 'vet/vet-form.html'
    form_class = VetForm
    
    def get_success_url(self):
        return reverse('vet-details', kwargs={"pk": self.object.pk})


class VetDeleteView(LoginRequiredMixin,DeleteView):
    model = Vet
    success_url = reverse_lazy('vet-list')
    

class SignUpView(CreateView):
    model = User
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("login")