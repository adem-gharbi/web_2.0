from django.shortcuts import render
from django.http import HttpResponse
from .models import Specialty
from django .views.generic import ListView , CreateView
from django .urls import reverse_lazy
# Create your views here.
def home(req,name):
    return HttpResponse("Hello {name} !!! ")



#def listSpecialities(request):
   # list=speciality.object.all()
   # return render(request,"accounts/list.html",
       #           {'specialities':list})
class ListSpecialityView(ListView):

    model=Specialty
    template_name="accounts/liste.html"
    content_object_name='specialities'

class AddspecialityView(CreateView):
    model=Specialty
    template_name="account/form.html"
    fields='__all__'
    success_url=reverse_lazy('listeSpecialities')





    
def detailSpeciality(req,id):
     try:
        speciality = Specialty.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
     except speciality.DoesNotExist:
        raise Http404("this doctor doesn't exist!")
     return render(req, 'accounts/detail_speciality.html', 
                   {'spec': speciality,"doctors":liste_doc})



