from django.shortcuts import render,redirect,get_object_or_404
from.models import Patient,DiseaseCategory
from django.contrib import messages
from django.db.models import Q

# Create your views here.
def home(request):
    return render(request,'home.html')

def add_patient(request):
    categories = DiseaseCategory.objects.all()
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        gender=request.POST['gender']
        address=request.POST['address']
        contact=request.POST['contact']
        consulting=request.POST['consulting']
        
        
        disease_category_id = request.POST.get('disease_category')
        if not disease_category_id:
            messages.error(request, "Please select a disease category.")
            return redirect('add_patient')

        try:
            disease_category = DiseaseCategory.objects.get(id=disease_category_id)
        except DiseaseCategory.DoesNotExist:
            messages.error(request, "Invalid disease category.")
            return redirect('add_patient')
        disease_details = request.POST.get('disease_details', '')

        image = request.FILES.get('image')
        report_file = request.FILES.get('report_file')
        Patient.objects.create(name=name,age=age,gender=gender,address=address,contact=contact,consulting=consulting,
        disease_category=disease_category,                      
        disease_details=disease_details,
        image=image,
        report_file=report_file)
        messages.success(request, '✅ New patient added successfully!')
        return redirect('read_patient')
    return render(request,'add_patient.html',{'categories':categories})
def read_patient(request):
    search = request.GET.get('q')
    if search:
        data = Patient.objects.filter(
            Q(name__icontains=search) |
            Q(age__icontains=search) |
            Q(gender__icontains=search) |
            Q(address__icontains=search) |
            Q(contact__icontains=search) |
            Q(consulting__icontains=search) 
              # works only if disease_category is FK
        ).distinct()
    else:
        data = Patient.objects.all().order_by('-id')

    return render(request, 'read_patient.html', {'data': data, 'search': search})  # ✅ Correct


def update_patient(request,sid):
    data=get_object_or_404(Patient,id=sid)
    categories = DiseaseCategory.objects.all()
    if request.method=='POST':
        data.name=request.POST['name']
        data.age=request.POST['age']
        data.gender=request.POST['gender']
        data.address=request.POST['address']
        data.contact=request.POST['contact']
        data.consulting=request.POST['consulting']
        
        data.disease_category_id = request.POST['disease_category']
        data.disease_details = request.POST.get('disease_details', '')
        if  request.FILES.get('image'):
            data.image = request.FILES['image']

        if request.FILES:
            data.report_file = request.FILES['report_file']


        data.save()
        messages.success(request, f'✅ Patient "{data.name}" updated successfully!')
        return redirect('read_patient')
    return render(request,'update_patient.html',{'data':data,'categories':categories})



def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)  # ✅ avoids No Patient matches error

    if request.method == 'POST':
        patient.delete()
        messages.warning(request, f'🗑️ "{Patient.name}" deleted successfully!')
        return redirect('read_patient')  # ✅ after deletion, redirect to list page

    # ✅ render confirmation page
    return render(request, 'delete_patient.html', {'patient': patient})

def consulting_patient(request, consulting):
    patients = Patient.objects.filter(consulting=consulting)
    count = patients.count()  # ✅ Count patients under this consulting
    return render(request, 'consulting_patient.html', {
        'patients': patients,
        'consulting': consulting,
        'count': count
    })

def add_category(request):
    if request.method == 'POST':
        category_name = request.POST['category']
        DiseaseCategory.objects.create(category=category_name)
        messages.success(request, f'✅ Category "{category_name}" added successfully!')
        return redirect('category_list')
    return render(request, 'add_category.html')

def category_list(request):
    categories = DiseaseCategory.objects.all().order_by('-id')
    return render(request, 'category_list.html', {'categories': categories})

def delete_patient(request, id):
    patient = get_object_or_404(Patient, id=id)
    patient.is_deleted = True
    patient.save()
    messages.warning(request, f'🗑️ Patient "{patient.name}" moved to Deleted History!')
    return redirect('read_patient')

def deleted_history(request):
    deleted_patients = Patient.objects.filter(is_deleted=True).order_by('-created_at')
    return render(request, 'deleted_history.html', {'deleted_patients': deleted_patients})
