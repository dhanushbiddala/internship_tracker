from django.contrib import messages
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ApplicationForm, ApplicationFilter, ReportFilter
from .models import Application
from django.db import transaction

def list_applications(request):
    form = ApplicationFilter(request.GET or None)
    applications = Application.objects.select_related('company', 'position', 'location', 'season', 'status', 'mode')

    if form.is_valid():
        filter_fields = ['company', 'position', 'location', 'season', 'status', 'mode']
        for field_name in filter_fields:
            value = form.cleaned_data.get(field_name)
            if value:
                applications = applications.filter(**{field_name: value})

    return render(
        request,
        'applications/application_list.html',
        {
            'applications': applications,
            'form': form
        }
    )

@transaction.atomic
def create_application(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sucessfully Added')
            return redirect('list_applications')
    else:
        form = ApplicationForm()

    return render(
        request,
        'applications/create_application.html',
        {'form': form, 'page_title': 'Add Application', 'button_text': 'Add Application'}
    )

@transaction.atomic
def update_application(request, pk):
    application = get_object_or_404(Application, pk=pk)

    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            messages.success(request, 'Sucessfully Updated')
            return redirect('list_applications')
    else:
        form = ApplicationForm(instance=application)

    return render(
        request,
        'applications/create_application.html',
        {'form': form, 'page_title': 'Edit Application', 'button_text': 'Save Changes'}
    )

@transaction.atomic
def delete_application(request, pk):
    application = get_object_or_404(Application, pk=pk)

    if request.method == 'POST':
        application.delete()
        messages.success(request, 'Sucessfully Deleted')
        return redirect('list_applications')

    return render(
        request,
        'applications/confirm_delete.html',
        {'application': application}
    )

def report(request):
    status_order = ['Accepted', 'Applied', 'OA', 'First Round', 'Second Round', 'Team Matching', 'Rejected']

    form = ReportFilter(request.GET or None)
    report = None

    if form.is_valid():
        season = form.cleaned_data['season']

        applications = Application.objects.filter(season=season)
        total = applications.count()

        status_count = {
            row['status__status']: row['count']
            for row in applications.values('status__status').annotate(count=Count('id'))
        }

        breakdown = []
        for label in status_order:
            count = status_count.get(label, 0)
            percentage = 0
            if total:
                percentage = (count / total) * 100
            breakdown.append({
                'label': label,
                'count': count,
                'percentage': percentage
            })

        report = {
            'season': season,
            'total': total,
            'breakdown': breakdown
        }

    return render(
        request,
        'applications/report.html',
        {'form': form, 'report': report}
    )
