from django.shortcuts import render, redirect, get_object_or_404
from .models import Medicine
from .forms import MedicineForm

def home(request):
    medicines = Medicine.objects.all().order_by('time_to_take')
    form = MedicineForm()

    if request.method == 'POST':
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')

    morning_medicines = []
    afternoon_medicines = []
    night_medicines = []

    for med in medicines:
        hour = med.time_to_take.hour
        if 5 <= hour < 12:
            morning_medicines.append(med)
        elif 12 <= hour < 18:
            afternoon_medicines.append(med)
        else:
            night_medicines.append(med)

    context = {
        'form': form,
        'medicines': medicines,
        'morning_medicines': morning_medicines,
        'afternoon_medicines': afternoon_medicines,
        'night_medicines': night_medicines,
    }

    return render(request, 'home.html', context)

def delete_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)
    medicine.delete()
    return redirect('home')

def edit_medicine(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)

    if request.method == 'POST':
        form = MedicineForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MedicineForm(instance=medicine)

    return render(request, 'edit.html', {'form': form})