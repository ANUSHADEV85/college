import datetime

from django.shortcuts import redirect, render
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import Group,User
from myapp.models import *

# Create your views here.
def HomePage(request):
    return render(request,"Home.html")


# Create your views here.
def Registerpage(request):
    return render(request,"register.html")

def Registerpage_post(request):
   
    nm=request.POST['name']
    ph=request.POST['phone']
    pin=request.POST['pin']
    plc=request.POST['place']
    pst=request.POST['post']
    img=request.FILES['image']
    pcnt=request.POST['parentscontact']
    usrnm=request.POST['Username']
    pw=request.POST['Password']


    user=User.objects.create_user(username=usrnm,password=pw)
    user.save()
    user.groups.add(Group.objects.get(name='User'))

    ob=student_table()
    ob.login=user
    ob.name=nm
    ob.phone=ph
    ob.pin=pin
    ob.place=plc
    ob.post=pst
    ob.image=img
    ob.parentscontact=pcnt
    ob.username=usrnm
    ob.password=pw
    ob.save()
    return redirect('/myapp/Loginpage/')

# Create your views here.
def Loginpage(request):
    return render(request,"Login.html")



def login_get(request):
    username=request.POST["username"]
    password=request.POST["pass"]
    user = authenticate(request,username=username,password=password )
    if user is not None:
        if user.groups.filter(name="admin").exists():
            login(request,user)
            return redirect('/myapp/admin_home/')
        elif user.groups.filter(name="user").exists():
            login(request,user)
            return redirect('/myapp/student_home/')
    else:
        return redirect('/myapp/loginpage/')


def admin_home(request):
    return render(request,'admin/Homepage.html')

def student_home(request):
    return render(request,'student/Home.html')

# Create your views here.
def admin_adddepartment(request):
    return render(request,'admin/add_department.html')

def admin_adddepartment_post(request):
    dept=request.POST['Department']

    ob=department_table()
    ob.department=dept
    ob.save()
    return redirect('/myapp/admin_viewdepartment')





# Create your views here.
def admin_viewdepartment(request):
    ob=department_table.objects.all()
    return render(request,'admin/view_department.html',{'data':ob})



# Create your views here.
def admin_editdepartment(request,id):
    request.session['id']=id
    ab=department_table.objects.get(id=id12)
    return render(request,'admin/edit_department.html',{'data':ab})

def admin_editdepartment_post(request):
    dept=request.POST['Department']

    ob=department_table.objects.get(id=request.session['id'])
    ob.department=dept
    ob.save()
    return redirect('/myapp/admin_viewdepartment')


def deptdelete(request,id):
    ab=department_table.objects.get(id=id)
    ab.delete()
    return redirect('/myapp/admin_viewdepartment/')



# Create your views here.
def admin_viewcourse(request):
    ob=course_table.objects.all()
    return render(request,'admin/view_course.html',{'data':ob})


# Create your views here.
def admin_addcourse(request):
    ab=department_table.objects.all()
    return render(request,'admin/add_course.html',{'data':ab})

def admin_addcourse_post(request):
    dpt=request.POST['dept']
    adcrs=request.POST['course']
    adsem=request.POST['sem']

    ob=course_table()
    ob.course=adcrs
    ob.sem=adsem
    ob.department_id=dpt
    ob.save()
    return redirect('/myapp/admin_viewcourse')


def coursedelete(request,id):
    ab=course_table.objects.get(id=id)
    ab.delete()

    return redirect('/myapp/admin_viewcourse/')
# Create your views here.
def admin_editcourse(request):
    return render(request,'admin/edit_course.html')


# Create your views here.
def admin_viewsubject(request):
    ob=subject_table.objects.all()
    return render(request,'admin/view_subject.html',{'data':ob})


def subjdelete(request,id):
    ab=subject_table.objects.get(id=id)
    ab.delete()
    return redirect('/myapp/admin_viewsubject/')

# Create your views here.
def admin_addsubject(request):
    ab=course_table.objects.all()
    return render(request,'admin/add_subject.html',{'data':ab})

def admin_addsubject_post(request):
    adsub=request.POST['subject']
    adcrs=request.POST['course']

    ob=subject_table()
    ob.subject=adsub
    ob.course_id=adcrs
    ob.save()
    return redirect('/myapp/admin_viewsubject')

# Create your views here.
def admin_editsubject(request):
    return render(request,'admin/edit_subject.html')


# Create your views here.
def admin_sentreply(request,id):
    request.session['rid']=id
    return render(request,'admin/send_reply.html')

def admin_sendreply_post(request):
    reply=request.POST['REPLY']
    complaint_table.objects.filter(id=request.session['rid']).update(reply=reply)
    return redirect('/myapp/admin_viewcomplaint/')


# Create your views here.
def admin_viewcomplaint(request):
    ob=complaint_table.objects.all()
    return render(request,'admin/view_complaint.html',{'data':ob})

# Create your views here.
def admin_viewstudent(request):
    ob=student_table.objects.all()
    return render(request,'admin/view_student.html',{'data':ob})

# Create your views here.
def student_viewdepartment(request):
    ob=department_table.objects.all()
    return render(request,'student/view_department.html',{'data':ob})

# Create your views here.
def student_viewcourse(request):
    ob=course_table.objects.all()
    return render(request,'student/view_course.html',{'data':ob})

# Create your views here.
def student_viewsubject(request):
    ob=subject_table.objects.all()
    return render(request,'student/view_subject.html',{'data':ob})

# Create your views here.
def student_sendcomplaint(request):
    return render(request,'student/send_complaint.html')



def student_sendcomplaint_post(request):
    complaint=request.POST['COMPLAINT']
    
    ob=complaint_table()
    ob.student=student_table.objects.get(login_id=request.user.id)
    ob.reply="pending"
    ob.date=datetime.datetime.now().today()
    ob.complaint=complaint
    ob.save()
    return redirect('/myapp/student_viewreply/')

# Create your views here.
def student_viewreply(request):
    ob=complaint_table.objects.filter(student__login_id=request.user.id)
    return render(request,'student/view_reply.html',{'data':ob})

# Create your views here.
def student_viewprofile(request):
    ab=student_table.objects.get(login_id=request.user.id)
    return render(request,'student/view_profile.html',{'data':ab})

