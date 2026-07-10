import io
import time
from venv import logger
import cv2
import numpy as np
import requests
from django.shortcuts import render, redirect

from .checkfinger import CFP
from .forms import LoginForm
from django.contrib import messages
from asgiref.sync import async_to_sync
import asyncio
from pyzkfp import ZKFP2
from PIL import Image
zkfp2 = ZKFP2()
zkfp2open = True
try:
    zkfp2.Init() # Initialize the ZKFP2 class
    # Get device count and open first device
    device_count = zkfp2.GetDeviceCount()
    print(f"{device_count} devices found")
    zkfp2.OpenDevice(0) 
    cfp = CFP()
except:
    print("no device detected")
    zkfp2open = False

# while True:

class FingId():
    a = 1

    def get_a(self):
        return self.a
    
    def add_a(self):
        self.a = self.a + 1

fing = FingId()

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        print(form.is_valid())
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            print("Let's try this together")
            try:
                response = requests.post('http://127.0.0.1:8080/api/login/', data={'username': username, 'password': password})
                response.raise_for_status()
                # Store the authentication token or session information
                request.session['auth_token'] = response.json()['token']
                return render(request,'dashboard.html')
            except requests.exceptions.RequestException as e:
                # Handle login errors
                logger.error(f'Login error for user: {username} - {e}')
                form.add_error(None, 'Invalid username or password')
    else:
        print("form is not valid")
        form = LoginForm()

    return render(request, 'index.html', {'form': form})

def election_view(request, election_id=None):
    print(election_id)
    if request.method == "GET":
        print("I am getting")
        try:
            response = requests.get('http://127.0.0.1:8080/api/election/elections')
            response.raise_for_status()
            elections = response.json()
            print("After me you will see elections")
            print(elections)
            if elections:
                if (election_id == None):
                    election_id = elections[0]['id']
                response1 = requests.get(f'http://127.0.0.1:8080/api/election/posts/?election={election_id}')
                response1.raise_for_status()
                posts = response1.json()
                new_post = []
                for post in posts:
                    a = post
                    a['contestants'] = get_contestants(post=post['id'])
                    new_post.append(a)
        
                response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election_id}')

                print("I succed to get here")
                print(election_id)
                response2.raise_for_status()
                election_name = response2.json()['electionName']
                
                # election_name = response2.json()['id']
                context = {
                    'elections': elections,
                    'posts': new_post,
                    'elections_name': election_name,
                    'election_id': election_id,
                }
                return render(request, 'elections.html', context)       
        except requests.exceptions.RequestException as e:
            logger.error(f'couldnt get data')
        context = {
                    'elections': None,
                    'posts': None,
                    'elections_name': None,
                    'election_id': None,
                }
        return render(request, 'elections.html', context)
    
    if request.method == "POST":
        data = request.POST
        electionName = request.POST['election_name'] 
        department = request.POST['department'] 
        level = request.POST['level'] 
        date = request.POST['election_date'] 
        print(data)
         
        if not electionName:
            messages.error(request, "Election Name is Required")
            return render(request, "addelection.html")
        electionresponse = requests.post('http://127.0.0.1:8080/api/election/elections/', data={'electionName': electionName.upper(), 'department': department, 'classs': level} ,)
        if electionresponse.status_code == 201:
                # Redirect the user to a success page or the election list page
                messages.success(message="Election Created Successful", request=request)
                return redirect('elections', election_id=1)
        messages.error(message="Elections Not created", request=request)

        return redirect('elections', election_id=1)
        
def get_contestants(post):
    response = requests.get(f'http://127.0.0.1:8080/api/election/contestants/?post={post}')
    contestant = response.json()
    # print(contestant)
    return contestant

def students_view(request):
    data = []
    if request.method == "GET":
        print("I am getting")
        try:
            response = requests.get('http://127.0.0.1:8080/api/election/students')
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f'couldnt get data')
            
            
    return render(request, 'students.html', {'students': data})

def addstudent_view(request):
    if request.method == 'POST':
        print("I'm about to get fingerpring")
        fing = get_fingerprint(request)
        print("I just got the fingerprint")
        matricule = request.POST['matricule']
        data = {
        "name": request.POST['name'],
        "level": request.POST['level'],
        "faculty": request.POST['faculty'],
        "department": request.POST['department'],
        "gender": request.POST['gender'],
        "matricule": request.POST['matricule']
     }
        files = {
        "image": (f"{matricule}.jpg", request.FILES['picture']),
        "fingerprint": (f"{matricule}.jpg", fing, "image/jpeg"),
     }
        print(data)
        electionresponse = requests.post('http://127.0.0.1:8080/api/election/students/', data=data, files=files)
        if electionresponse.status_code == 201:
            messages.success(request, "Student added Succesully")
            return redirect('students')
        else:
            error_data = electionresponse.json()
            error_message = error_data.get('error', 'Unknown error')
            messages.error(request, error_message)

    return render(request, 'addstudent.html')
  
def vote1_view(request, election):
    if request.method == 'GET':
        print("electionin vote one")
        print(election)
        print("elensjdksjksdjks")
        context = {'election': election}
        return render(request, 'vote1.html', context)
    if request.method == 'POST':
        stud_id = request.POST['voter_id']
        response = requests.get(f'http://127.0.0.1:8080/api/election/students/{stud_id}')
        response.raise_for_status()
        student = response.json()
        print("The student fingerprint score is")
        url = student['fingerprint']
        t = requests.get(url)
        print(type(t))
        img = Image.open(io.BytesIO(t.content))
        img1 = cv2.UMat(np.array(img))
        img2a = get_fingerprint(request)
        img2b = Image.open(img2a)
        print(type(img2b))
        img2 = cv2.UMat(np.array(img2b))
        print("And Voteing ")
        print(img2)
        
        c = cfp.compare_fingerprints(img1, img2)

        print("now we have no proplem")
        print(c)
        # print(cfp.compare_fingerprints(student['fingerprint'], student['fingerprint']) )
        if c > 0.01:
            print("Checking Validity of election")
            return redirect('vote2', election=election, student=stud_id)
    messages.error(request, "Fingerprint Mismatch")
    return redirect('vote1', election=election)
   
def get_fingerprint(request):
    # messages.info(request, "Input Fingerprint")
    im = None
    while True:
        capture = zkfp2.AcquireFingerprint()
        if capture:
            # print(f'fingerprint captured {i}')
            tmp, im = capture
            img = Image.frombytes("L", (288, 370), im)
            zkfp2.show_image(im)
            # templates.append(im)
            break
    
    # Convert the Pillow image to a BytesIO object
    #img.save("pic4.jpg")
    image_file = io.BytesIO()
    img.save(image_file, format="JPEG")
    image_file.seek(0)
    print(image_file)
    return image_file
    
def vote2_view(request, election, student):
    if request.method == 'GET':
        print("I am the election")
        print(election)
        print("I am the election")
        response1 = requests.get(f'http://127.0.0.1:8080/api/election/posts/?election={election}')
        response1.raise_for_status()
        posts = response1.json()
        new_post = []
        for post in posts:
            a = post
            a['contestants'] = get_contestants(post=post['id'])
            new_post.append(a)
        response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election}')
        response2.raise_for_status()
        election_name = response2.json()['electionName']
        # election_name = response2.json()['id']
        context = {
            'elections': election,
            'posts': new_post,
            'elections_name': election_name,
            'election_id': election,
            'p': False,
            'student': student,
        }
        return render(request, 'vote2.html', context)
    if request.method == 'POST':
        vote_info = request.POST
        print("I am the election")
        print(election)
        print("I am the election")
        response1 = requests.get(f'http://127.0.0.1:8080/api/election/posts/?election={election}')
        response1.raise_for_status()
        posts = response1.json()
        for post in posts:        
            contestant = vote_info[str(post['id'])]
            voteresponse = requests.post('http://127.0.0.1:8080/api/election/votes/', data={'contestant': contestant, 'post': post['id'], 'student': student} ,)
            if voteresponse.status_code == 201:
                print("success")
                # Redirect the user to a success page or the election list page
            else:
                error_data = voteresponse.json()
                error_message = error_data.get('error', 'Unknown error')
                print(f"Error: {error_message}")
        return redirect('vote1', election=election)

def vote_view(request, election):
    if request.method == 'POST':
        print(request.POST)
        # return render(request, 'vote.html')
    # print("first call vote view")
    # response = vote_view1(request, election)
    # print("last call vote view")
    #     capture = zkfp2.AcquireFingerprint()
    #     if capture:
    #         print("Captured")
    #         break# connect to the first device
    else:
        response1 = requests.get(f'http://127.0.0.1:8080/api/election/posts/?election={election}')
        response1.raise_for_status()
        posts = response1.json()
        new_post = []
        for post in posts:
            a = post
            a['contestants'] = get_contestants(post=post['id'])
            new_post.append(a)
        response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election}')
        response2.raise_for_status()
        election_name = response2.json()['electionName']
        # election_name = response2.json()['id']
        context = {
            'elections': election,
            'posts': new_post,
            'elections_name': election_name,
            'election_id': election,
            'p': False,
        }
        return render(request, 'vote.html', context)

def addpost_view(request, election):
    if request.method == 'GET':
        response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election}')
        data = response2.json()
        print(data)
        return render(request, 'addpost.html', {'election': data})
    if request.method == 'POST':
        postname = request.POST['postName']
        electionresponse = requests.post('http://127.0.0.1:8080/api/election/posts/', data={'postName': postname.upper(), 'election': election })
        if electionresponse.status_code == 201:
                print("This was a success")
                # Redirect the user to a success page or the election list page
                return redirect('elections', election_id=election)
        return redirect('elections', election_id=election)
    
def addcontestant_view(request, election, post):
    if request.method == 'GET':
        print(f"the post is {post}")
        response = requests.get(f'http://127.0.0.1:8080/api/election/posts/{post}')
        data1 = response.json()
        # print(data1)
        response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election}')
        data = response2.json()
        # print(data)
        response3 = requests.get(f'http://127.0.0.1:8080/api/election/students')
        data2 = response3.json()
        # print(data2)
        return render(request, 'addcontestant.html', {'election': data, 'post': data1, 'students': data2}, )

    if request.method == 'POST':
        print("Printing Election and Post")
        print(election)
        print(post)
        print("printed election and post")
        contestant = request.POST['contestant']
        electionresponse = requests.post('http://127.0.0.1:8080/api/election/contestants/', data={"post": post,"student": contestant ,"election": election,"voteCount": 0 })
        if electionresponse.status_code == 201:
                print("This was a success")
        return redirect('elections', election_id=election)
    

    return render(request, 'addcontestant.html',  )

def addvoters_view(request):
    return render(request, 'addvoters.html')

def addelection_view(request):
    return render(request, 'addelection.html')

def results_view(request, election):
    if request.method == 'GET':
        response1 = requests.get(f'http://127.0.0.1:8080/api/election/posts/?election={election}')
        response1.raise_for_status()
        posts = response1.json()
        new_post = []
        for post in posts:
            a = post
            a['contestants'] = get_contestants(post=post['id'])
            new_post.append(a)
        response2 = requests.get(f'http://127.0.0.1:8080/api/election/elections/{election}')
        response2.raise_for_status()
        election_name = response2.json()['electionName']
        # election_name = response2.json()['id']
        context = {
            'elections': election,
            'posts': new_post,
            'elections_name': election_name,
            'election_id': election,
        }
        return render(request, 'results.html', context) 
    return render(request, 'results.html')

def results_view1(request):
    if request.method == 'GET':
        response = requests.get(f'http://127.0.0.1:8080/api/election/elections')
        data = response.json()
        return render(request, 'results1.html', {'elections': data}, )
    if request.method == 'POST':
        election = request.POST['election']
        return redirect('results', election=election)

