from django import forms
import re
from .models import Status, Company, Application, Location, Position, Season, WorkMode

class ApplicationForm(forms.ModelForm):
    new_company = forms.CharField(
        required=False,
        label='New Company',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter new company'})
    )

    new_position = forms.CharField(
        required=False,
        label='New Position',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter new position'})
    )

    new_location_city = forms.CharField(
        required=False,
        label='New Location City',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter new city'})
    )

    new_location_state = forms.CharField(
        required=False,
        label='New Location State',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter State, Country or Remote'})
    )

    new_season = forms.CharField(
        required=False,
        label='New Season',
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter new season'})
    )

    class Meta:
        model = Application
        fields = ['company', 'position', 'location', 'season', 'status', 'mode']
        widgets = {
            'company': forms.Select(attrs={'class': 'form-select'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
            'location': forms.Select(attrs={'class': 'form-select'}),
            'season': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'mode': forms.Select(attrs={'class': 'form-select'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['company'].label = 'Company'
        self.fields['position'].label = 'Position'
        self.fields['location'].label = 'Location'
        self.fields['season'].label = 'Season'
        self.fields['status'].label = 'Status'
        self.fields['mode'].label = 'Work Mode'

        for field_name in ['company', 'position', 'location', 'season']:
            self.fields[field_name].required = False
            self.fields[field_name].empty_label = 'Select existing option'

        self.fields['status'].empty_label = 'Select status'
        self.fields['mode'].empty_label = 'Select work mode'

        self.fields['company'].queryset = self.fields['company'].queryset.order_by('name')
        self.fields['position'].queryset = self.fields['position'].queryset.order_by('position')
        self.fields['location'].queryset = self.fields['location'].queryset.order_by('state', 'city')
        self.fields['season'].queryset = self.fields['season'].queryset.order_by('season')
        self.fields['status'].queryset = self.fields['status'].queryset.order_by('status')
        self.fields['mode'].queryset = self.fields['mode'].queryset.order_by('mode')

    def get_input(self, field, new_val):
        old = self.cleaned_data.get(field)
        new = (self.cleaned_data.get(new_val) or '').strip()

        if new:
            return new

        if old:
            return old

        self.add_error(field, 'Choose an existing option or enter a new one.')
        return None

    def clean_new_company(self):
        value = (self.cleaned_data.get('new_company') or '').strip()

        if value:
            if len(value) > 100:
                raise forms.ValidationError('Company name too long')
            if not re.match(r"^[A-Za-z0-9 ]+$", value):
                raise forms.ValidationError('Company contains invalid characters')

        return value

    def clean_new_position(self):
        value = (self.cleaned_data.get('new_position') or '').strip()

        if value:
            if len(value) > 100:
                raise forms.ValidationError('Position title too long')
            if not re.match(r"^[A-Za-z0-9 ]+$", value):
                raise forms.ValidationError('Position contains invalid characters')

        return value

    def clean_new_location_city(self):
        value = (self.cleaned_data.get('new_location_city') or '').strip()

        if value:
            if len(value) > 100:
                raise forms.ValidationError('City name too long')
            if not re.match(r"^[A-Za-z ]+$", value):
                raise forms.ValidationError('City contains invalid characters')

        return value

    def clean_new_location_state(self):
        value = (self.cleaned_data.get('new_location_state') or '').strip()

        if value:
            if len(value) > 100:
                raise forms.ValidationError('State name too long')
            if not re.match(r"^[A-Za-z ]+$", value):
                raise forms.ValidationError('State contains invalid characters')

        return value

    def clean_new_season(self):
        value = (self.cleaned_data.get('new_season') or '').strip()

        if value:
            if len(value) > 100:
                raise forms.ValidationError('Season label too long')
            if not re.match(r"^[A-Za-z0-9 ]+$", value):
                raise forms.ValidationError('Season contains invalid characters')

        return value

    def clean(self):
        cleaned_data = super().clean()

        cleaned_data['company'] = self.get_input('company', 'new_company')
        cleaned_data['position'] = self.get_input('position', 'new_position')
        cleaned_data['season'] = self.get_input('season', 'new_season')

        old_location = cleaned_data.get('location')
        new_location_city = (cleaned_data.get('new_location_city') or '').strip()
        new_location_state = (cleaned_data.get('new_location_state') or '').strip()
        if new_location_city or new_location_state:
            if not new_location_city:
                self.add_error('new_location_city', 'Enter a city for the new location.')
            if not new_location_state:
                self.add_error('new_location_state', 'Enter a state or region for the new location.')
            if new_location_city and new_location_state:
                cleaned_data['location'] = {
                    'city': new_location_city,
                    'state': new_location_state
                }
        elif not old_location:
            self.add_error('location', 'Choose an existing option or enter a new one.')

        if not cleaned_data.get('status'):
            self.add_error('status', 'Choose an existing status.')
        if not cleaned_data.get('mode'):
            self.add_error('mode', 'Choose an existing work mode.')

        return cleaned_data

    def save(self, commit=True):
        application = super().save(commit=False)

        company_value = self.cleaned_data['company']
        position_value = self.cleaned_data['position']
        location_value = self.cleaned_data['location']
        season_value = self.cleaned_data['season']

        if isinstance(company_value, str):
            application.company = Company.objects.get_or_create(name=company_value)[0]
        else:
            application.company = company_value

        if isinstance(position_value, str):
            application.position = Position.objects.get_or_create(position=position_value)[0]
        else:
            application.position = position_value

        if isinstance(season_value, str):
            application.season = Season.objects.get_or_create(season=season_value)[0]
        else:
            application.season = season_value

        if isinstance(location_value, dict):
            application.location = Location.objects.get_or_create(
                city=location_value['city'],
                state=location_value['state']
            )[0]
        else:
            application.location = location_value

        application.status = self.cleaned_data['status']
        application.mode = self.cleaned_data['mode']

        if commit:
            application.save()

        return application

class ApplicationFilter(forms.Form):
    company = forms.ModelChoiceField(
        queryset=Company.objects.none(), label='Company',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    
    position = forms.ModelChoiceField(
        queryset=Position.objects.none(), label='Position',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    location = forms.ModelChoiceField(
        queryset=Location.objects.none(),
        label='Location', required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    season = forms.ModelChoiceField(
        queryset=Season.objects.none(),
        label='Season', required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    status = forms.ModelChoiceField(
        queryset=Status.objects.none(),
        label='Status',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    mode = forms.ModelChoiceField(
        queryset=WorkMode.objects.none(),
        label='Work Mode',
        required=False,
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['company'].queryset = Company.objects.order_by('name')
        self.fields['position'].queryset = Position.objects.order_by('position')
        self.fields['location'].queryset = Location.objects.order_by('state', 'city')
        self.fields['season'].queryset = Season.objects.order_by('season')
        self.fields['status'].queryset = Status.objects.order_by('status')
        self.fields['mode'].queryset = WorkMode.objects.order_by('mode')

        self.fields['company'].empty_label = 'All companies'
        self.fields['position'].empty_label = 'All positions'
        self.fields['location'].empty_label = 'All locations'
        self.fields['season'].empty_label = 'All seasons'
        self.fields['status'].empty_label = 'All statuses'
        self.fields['mode'].empty_label = 'All work modes'

class ReportFilter(forms.Form):
    season = forms.ModelChoiceField(queryset=Season.objects.none(), label='Season', widget=forms.Select(attrs={'class': 'form-select'}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['season'].queryset = Season.objects.order_by('season')
        self.fields['season'].empty_label = 'Select a season'
