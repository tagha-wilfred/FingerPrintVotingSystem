from django import forms

class LoginForm(forms.Form):
    username = forms.CharField(label='Username', required=True)
    password = forms.CharField(widget=forms.PasswordInput, label='Password', required=True)

# class AddElection(forms.Form):
#     election_name = forms.CharField(label='Election Name', required=True)

class AddPost(forms.Form):
    postName = forms.CharField()

class AddContestant(forms.Form):
    contestant = forms.ChoiceField(label="Department" , required=True)

class ElectionForm(forms.Form):
    election_name = forms.CharField(max_length=100)
    department = forms.ChoiceField(label="Department" , required=True)
    level = forms.ChoiceField(label="Department" , required=True)
    election_date = forms.DateField()


class StudentForm(forms.Form):
    name = forms.CharField(label='Name', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'required': True}))
    matricule = forms.CharField(label='Matricule', max_length=50, widget=forms.TextInput(attrs={'class': 'form-control', 'required': True}))
    level = forms.ChoiceField(label='Level', choices=[('', 'Select level'), ('Level200', 'Level200'), ('Level300', 'Level300'), ('Level400', 'Level400'), ('Level500', 'Level500')], widget=forms.Select(attrs={'class': 'form-select', 'required': True}))
    faculty = forms.ChoiceField(label='Faculty', choices=[('', 'Select Faculty'), ('FET', 'FET'), ('COT', 'COT')], widget=forms.Select(attrs={'class': 'form-select', 'required': True}))
    department = forms.ChoiceField(label='Department', choices=[('', 'Select Department'), ('Computer Engineering', 'Computer Engineering'), ('Electrical Engineering', 'Electrical Engineering'), ('Civil Engineering', 'Civil Engineering'), ('Mechanical Engineering', 'Mechanical Engineering')], widget=forms.Select(attrs={'class': 'form-select', 'required': True}))
    picture = forms.FileField(label='Picture', widget=forms.FileInput(attrs={'class': 'form-control-file', 'required': True}))
    # fingerprint = forms.CharField(label='Fingerprint', max_length=100, widget=forms.TextInput(attrs={'class': 'form-control', 'required': True}))
    gender = forms.ChoiceField(label='Gender', choices=[('', 'Select Gender'), ('male', 'Male'), ('female', 'Female')], widget=forms.Select(attrs={'class': 'form-control', 'required': True}))

