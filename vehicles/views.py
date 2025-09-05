from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Vehicle, UserAccessManager
from .forms import VehicleForm, CustomUserCreationForm
from django.contrib.auth import logout


def vehicle_list(request):
    vehicles = Vehicle.objects.all()
    return render(request, 'vehicles/vehicle_list.html', {'vehicles': vehicles})


@login_required
def vehicle_detail(request, pk):
    access = UserAccessManager(request.user)
    if not access.can_view():
        return render(request, 'vehicles/no_permission.html', {'message': 'You cannot view this.'}, status=403)
    vehicle = get_object_or_404(Vehicle, pk=pk)
    return render(request, 'vehicles/vehicle_detail.html', {'vehicle': vehicle})

@login_required
def vehicle_create(request):
    access = UserAccessManager(request.user)
    if not access.can_create():
        return render(request, 'vehicles/no_permission.html', {'message': 'Only Super Admins can create.'}, status=403)
    if request.method == 'POST':
        form = VehicleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm()
    return render(request, 'vehicles/vehicle_form.html', {'form': form, 'action': 'Create'})

@login_required
def vehicle_update(request, pk):
    access = UserAccessManager(request.user)
    if not access.can_edit():
        return render(request, 'vehicles/no_permission.html', {'message': 'Only Admins or Super Admins can edit.'}, status=403)
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        form = VehicleForm(request.POST, instance=vehicle)
        if form.is_valid():
            form.save()
            return redirect('vehicle_list')
    else:
        form = VehicleForm(instance=vehicle)
    return render(request, 'vehicles/vehicle_form.html', {'form': form, 'action': 'Update'})

@login_required
def vehicle_delete(request, pk):
    access = UserAccessManager(request.user)
    if not access.can_delete():
        return render(request, 'vehicles/no_permission.html', {'message': 'Only Super Admins can delete.'}, status=403)
    vehicle = get_object_or_404(Vehicle, pk=pk)
    if request.method == 'POST':
        vehicle.delete()
        return redirect('vehicle_list')
    return render(request, 'vehicles/vehicle_confirm_delete.html', {'vehicle': vehicle})

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Assign the new user to the 'User' group for View-only access
            from django.contrib.auth.models import Group
            user_group, created = Group.objects.get_or_create(name='User')
            user.groups.add(user_group)
            return redirect('login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'vehicles/register.html', {'form': form})

