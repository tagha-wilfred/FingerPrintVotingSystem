"""
URL configuration for loginForm project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""


from django.contrib import admin
from django.urls import path, include
from django.views.generic.base import TemplateView

from FBVS.views import (
    login_view, election_view, students_view, addpost_view, addvoters_view, vote1_view,
    addstudent_view, vote_view,results_view1, addelection_view, addcontestant_view, results_view, vote2_view,
    )

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('login/', login_view, name='login'),
    path('',  login_view, name='login'),
    path('students/', students_view, name='students'),
    path('addstudent/', addstudent_view, name='addstudent'),
    path('elections/', election_view, name='elections'),
    path('elections/<int:election_id>/', election_view, name='elections'),
    path('vote/<int:election>/', vote_view, name='vote'),
    path('vote1/<int:election>/', vote1_view, name='vote1'),
    path('vote2/<int:election>/<str:student>/', vote2_view, name='vote2'),
    path('addelection/', addelection_view, name='addelection'),
    path('addpost/<int:election>/', addpost_view, name='addpost'),
    path('addcontestant/<int:election>/<int:post>/', addcontestant_view, name='addcontestant'),
    path('addvoters/', addvoters_view, name='addvoters'),
    path('results1', results_view1, name='results1'),
    path('results/<int:election>/', results_view, name='results'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),

]

