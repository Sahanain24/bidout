from django.shortcuts import render, redirect, HttpResponse, get_object_or_404
from django.contrib.auth import authenticate
from django.contrib import messages
from datetime import date as date, datetime as dt
from .models import *
from django.db.models import Q, Min, Max
# Create your views here.


def index(request):
    return render(request, 'index.html')

# ----------customerSignup--------------------------------


def customerSignup(request):
    if request.POST:
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        image = request.FILES["image"]
        password = request.POST['password']

        log = Login.objects.create_user(
            username=email,
            password=password,
            view_password=password,
            is_active=0,
            user_type='Customer')
        log.save()
        reguser = Customer.objects.create(
            loginId=log,
            firstName=firstName,
            lastName=lastName,
            email=email,
            phone=phone,
            place=place,
            image=image,)
        reguser.save()
        messages.success(request, "Registration Successful Wait For Approval")
        return redirect('/login')
    return render(request, 'signup.html')


def sellerSignup(request):
    if request.POST:
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        image = request.FILES["image"]
        password = request.POST['password']

        log = Login.objects.create_user(
            username=email,
            password=password,
            view_password=password,
            is_active=0,
            user_type='Seller')
        log.save()
        reguser = Seller.objects.create(
            loginId=log,
            firstName=firstName,
            lastName=lastName,
            email=email,
            phone=phone,
            place=place,
            image=image,)
        reguser.save()
        messages.success(request, "Registration Successful Wait For Approval")
        return redirect('/login')
    return render(request, 'signup.html')


def login(request):
    if request.POST:
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(username=email, password=password)
        if user is not None:
            if user.user_type == 'admin':
                messages.success(request, 'Welcome to Retrobid')
                return redirect('/adminHome')
            elif user.user_type == 'Customer':
                request.session['uid'] = user.id
                messages.success(request, 'Welcome to Retrobid')
                return redirect('/customerHome')
            elif user.user_type == 'Seller':
                request.session['uid'] = user.id
                messages.success(request, 'Welcome to Retrobid')
                return redirect('/sellerHome')
            elif user.user_type == 'refurbishment':
                request.session['uid'] = user.id
                messages.success(request, 'Welcome to Retrobid')
                return redirect('/refurHome')
            else:
                messages.success(request, 'Invalid')
        else:
            messages.success(request, 'Invalid')
    return render(request, 'login.html')


# ---------------ADMIN-----------------------------------------

def adminHome(request):
    return render(request, 'ADMIN/adminHome.html')

def deleteProduct(request):
    id = request.GET.get('id')
    Product.objects.filter(id=id).delete()
    messages.success(request, "Product deleted")
    return redirect('/adminViewProduct')

def adminViewProduct(request):
    pendingproducts = Product.objects.filter(bidstatus='PENDING')
    approvedproducts = Product.objects.filter(
        bidstatus='APPROVED').order_by('-id')
    print(approvedproducts, '!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!')
    today_date = date.today()
    # print(pendingproducts)
    data = {"pendingproducts": pendingproducts,
            "approvedproducts": approvedproducts,
            "today_date": today_date}
    if request.POST:
        bidDate = request.POST['bidDate']
        id = request.POST['id']
        pro = Product.objects.filter(id=id).update(bidStartDate=bidDate)
    return render(request, 'ADMIN/viewProducts.html', data)


def approveProduct(request):
    id = request.GET.get('id')
    Product.objects.filter(id=id).update(bidstatus='APPROVED')
    messages.success(request, "Product has been approved")
    return redirect('/adminViewProduct')


def adminFeedback(request):
    data = Feedback.objects.all()
    return render(request, 'ADMIN/Feedback.html', {'data': data})


# customer


def customerList(request):
    pendingcustomers = Customer.objects.filter(status="PENDING")
    approvedcustomers = Customer.objects.filter(status="APPROVED")
    data = {"pendingcustomers": pendingcustomers,
            "approvedcustomers": approvedcustomers}
    return render(request, 'ADMIN/customerList.html', data)


def approveCustomer(request):
    id = request.GET.get('id')
    Customer.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).update(is_active=1)
    messages.success(request, "Customer has been approved")
    return redirect('/adminHome')


def deleteCustomer(request):
    id = request.GET.get('id')
    # Customer.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).delete()
    messages.success(request, "Customer deleted")
    return redirect('/adminHome')


# seller
def sellerList(request):
    pendingsellers = Seller.objects.filter(status="PENDING")
    approvedsellers = Seller.objects.filter(status="APPROVED")
    data = {"approvedsellers": approvedsellers,
            "pendingsellers": pendingsellers}
    return render(request, 'ADMIN/sellerList.html', data)


def approveSeller(request):
    id = request.GET.get('id')
    Seller.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).update(is_active=1)
    messages.success(request, "Seller has been approved")
    return redirect('/adminHome')


def deleteSeller(request):
    id = request.GET.get('id')
    # Customer.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).delete()
    messages.success(request, "Seller deleted")
    return redirect('/adminHome')


#REFURIBISHMENT


def refuribishmentList(request):
    pendingrefur = Refurbishment.objects.filter(status="PENDING")
    approvedrefur = Refurbishment.objects.filter(status="APPROVED")
    data = {"approvedrefur": approvedrefur,
            "pendingrefur": pendingrefur}
    return render(request, 'ADMIN/refuribishmentList.html', data)


def approveRefur(request):
    id = request.GET.get('id')
    Refurbishment.objects.filter(loginId__id=id).update(status="APPROVED")
    Login.objects.filter(id=id).update(is_active=1)
    messages.success(request, "Refuribishment has been approved")
    return redirect('/adminHome')


def deleterefur(request):
    id = request.GET.get('id')
    Login.objects.filter(id=id).delete()
    messages.success(request, "Refuribishment deleted")
    return redirect('/adminHome')


# ---------------SELLER-----------------------------------------

def sellerHome(request):
    return render(request, 'SELLER/sellerHome.html')


def sellerFeedback(request):
    uid = request.session['uid']
    uid = Seller.objects.get(loginId=uid)
    if request.POST:
        feedback = request.POST['feedback']
        # print(Feedback)
        Feedback.objects.create(feedback=feedback, sellerId=uid)
        messages.success(request, 'Feedback addeded successfully')
        return redirect('/sellerHome')
    print(uid, "################################")
    return render(request, 'SELLER/sellerFeedback.html')


def sellerProfile(request):
    uid = request.session['uid']
    data = Seller.objects.filter(loginId=uid)
    return render(request, 'SELLER/sellerProfile.html', {'data': data})


def updateSeller(request):
    uid = request.session.get('uid')
    data = Seller.objects.filter(loginId=uid)

    if request.method == 'POST':
        # Extract data from POST request
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        phone = request.POST['phone']
        place = request.POST['place']

        # Check if 'image' is in request.FILES before accessing it
        if 'image' in request.FILES:
            image = request.FILES['image']

            data = Seller.objects.get(loginId=uid)
            data.firstName = firstName
            data.lastName = lastName
            data.phone = phone
            data.place = place
            data.image = image
            data.save()
        else:
            # If no new image is uploaded, update without changing the image
            Seller.objects.filter(loginId=uid).update(
                firstName=firstName,
                lastName=lastName,
                phone=phone,
                place=place
            )

        messages.success(request, 'Profile updated successfully')
        return redirect('/sellerProfile')

    # If it's not a POST request, render the update form with existing data
    return render(request, 'SELLER/updateSeller.html', {'data': data})




def makepayment(request):
    id = request.GET.get('id')  
    data = Repair.objects.get(id=id)  
    data.status = "Paid"
    a = data.save()
    if request.POST:
        messages.success(request, "Payment successful! Thank you.")
        return redirect('/viewRepairedPro') 
    return render(request, 'SELLER/makepayment.html', {'data': data})

def viewbill(request):
    data=Repair.objects.all()
    return render(request,'SELLER/viewbill.html',{'data':data})

########################################## --------PRODUCT--------###############################################

def addProduct(request):
    uid = request.session['uid']
    uid = Seller.objects.get(loginId=uid)
    if request.POST:
        productName = request.POST['productName']
        description = request.POST['description']
        amount = request.POST['amount']
        image = request.FILES["image"]
        # print(Feedback)
        Product.objects.create(
            sellerid=uid,
            productName=productName,
            description=description,
            amount=amount,
            image=image
        )
        messages.success(request, 'Product addeded successfully')
        return redirect('/sellerHome')
    return render(request, 'SELLER/addProduct.html')


def viewProduct(request):
    uid = request.session['uid']
    uid = Seller.objects.get(loginId=uid)
    data = Product.objects.filter(sellerid=uid).order_by('-id')
    return render(request, 'SELLER/viewProduct.html', {"data": data})


def viewBids(request):
    id = request.GET.get('id')
    data = BidTable.objects.filter(productId=id).order_by('-amount')
    today_date = date.today()
    if data:
        product = data[0].productId.productName
        img = data[0].productId.image
        highest_bid = data.first().amount
        return render(request, 'SELLER/viewBids.html', {"data": data, "highest_bid": highest_bid, "today_date": today_date, "product": product, "img": img})
    else:
        return render(request, 'SELLER/viewBids.html', {"data": data})
    
#refur

def proRepair(request):
    product_id = request.GET.get('id')
    product = Product.objects.get(id=product_id)
    refurbishments = Refurbishment.objects.all()  

    if request.method == 'POST':
        refur_id = request.POST.get('refurId')
        problem = request.POST.get('prblm')
        refurbishment = Refurbishment.objects.get(id=refur_id)

        Repair.objects.create(
            productId=product,
            sellerid=product.sellerid,
            refurId=refurbishment,
            prblm=problem,
            amount="0",  
            status="PENDING"
        )

        messages.success(request, 'Repair request submitted successfully!')
        return redirect('/sellerHome')

    return render(request, 'SELLER/repairForm.html', {
        'product': product,
        'refurbishments': refurbishments
    })


def viewRepairedPro(request):
    # id = request.GET.get('id') 
    data = Repair.objects.all()  
    return render(request, 'SELLER/viewRepairedPro.html', {'data': data})






# history


def bidHistory(request):
    uid = request.session['uid']
    uid = Seller.objects.get(loginId=uid)
    data = BidTable.objects.filter(
        productId__sellerid=uid, status='Bid Ended').order_by('-id')
    return render(request, 'SELLER/bidHistory.html', {"data": data})


# def declare_winner(request):
#     bid = request.GET.get('bid')
#     pid = request.GET.get('pid')
#     d=BidTable.objects.filter(id=bid)
#     p = Product.objects.filter(id=pid)
#     return redirect('/viewProduc')


def declare_winner(request):
    bid_id = request.GET.get('bid')
    product_id = request.GET.get('pid')
    customer_id = request.GET.get('cid')
    print(bid_id)
    print(product_id)

    bid = BidTable.objects.filter(id=bid_id).update(status="Bid Ended")
    product = Product.objects.filter(id=product_id).update(
        bidstatus="Bid Ended", customerid=customer_id)

    messages.success(request, 'Bid ended')
    return redirect('/viewProduct')


# ---------------CUSTOMER-----------------------------------------

def customerHome(request):
    uid = request.session['uid']
    today_date = date.today()
    data = Product.objects.all().order_by('-bidStartDate')
    print(data)
    return render(request, 'CUSTOMER/customerHome.html', {'data': data, 'today_date': today_date})


def cusBids(request):
    uid = request.session['uid']
    cusId = Customer.objects.get(loginId=uid)
    cusId = cusId.id
    uid = Customer.objects.get(loginId=uid)
    
    data = BidTable.objects.filter(customerId=uid, status='Bid Ended').order_by('-id')
    print(cusId,"--------------------------------")
    return render(request, 'CUSTOMER/cusBids.html', {"data": data,"cusId": cusId})

def pay(request):
    uid = request.session['uid']
    pid = request.GET.get('pid')
    print(pid,"<pid                               ",uid,'<uid',"--------------------------------")
    if request.POST:
        id = request.POST['id']
        print(id,"--------------------------------")
        Product.objects.filter(id=pid).update(paymentStatus='PAID')
        messages.success(request, 'Payment done successfully')
        return redirect('/cusBids')
    
    return render(request, 'CUSTOMER/payment.html',{"pid":pid})

def payment(request):
    id = request.GET.get('id')
    Product.objects.filter(id=id).update(paymentStatus='PAID')
    messages.success(request, 'Payment successful You Won the Bid🏆')
    return redirect('/cusBids')

def customerFeedback(request):
    uid = request.session['uid']
    uid = Customer.objects.get(loginId=uid)
    if request.POST:
        feedback = request.POST['feedback']
        # print(Feedback)
        Feedback.objects.create(feedback=feedback, customerId=uid)
        messages.success(request, 'Feedback addeded successfully')
        return redirect('/customerHome')
    print(uid, "################################")
    return render(request, 'CUSTOMER/customerFeedback.html')


def customerProfile(request):
    uid = request.session['uid']
    data = Customer.objects.filter(loginId=uid)
    return render(request, 'CUSTOMER/customerProfile.html', {'data': data})


def cusViewProducts(request):
    uid = request.session['uid']
    today_date = date.today()
    print(today_date, "############################")
    data = Product.objects.all().order_by('-bidStartDate')
    return render(request, 'CUSTOMER/cusViewProducts.html', {'data': data, 'today_date': today_date})


def placeBid(request):
    id = request.GET.get('id')
    uid = request.session.get('uid')
    data = Product.objects.filter(id=id)
    productId = Product.objects.get(id=id)
    customerId = Customer.objects.get(loginId=uid)
    min_amount = BidTable.objects.filter(
        productId=id).aggregate(min_amount=Max('amount'))
    min_amount_value = min_amount['min_amount']

    print(min_amount_value, "############################")
    if request.POST:
        amount = request.POST['bidAmount']
        bid = BidTable.objects.create(
            amount=amount,
            productId=productId,
            customerId=customerId,
        )
        bid.save()
        messages.success(request, 'Price Entered successfully')
        return redirect('/cusViewProducts')

    return render(request, 'CUSTOMER/placeBid.html', {'data': data, 'min_amount_value': min_amount_value})


def updateCustomer(request):
    uid = request.session.get('uid')
    data = Customer.objects.filter(loginId=uid)

    if request.method == 'POST':
        # Extract data from POST request
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        phone = request.POST['phone']
        place = request.POST['place']

        # Check if 'image' is in request.FILES before accessing it
        if 'image' in request.FILES:
            image = request.FILES['image']

            data = Customer.objects.get(loginId=uid)
            data.firstName = firstName
            data.lastName = lastName
            data.phone = phone
            data.place = place
            data.image = image
            data.save()
        else:
            # If no new image is uploaded, update without changing the image
            Customer.objects.filter(loginId=uid).update(
                firstName=firstName,
                lastName=lastName,
                phone=phone,
                place=place
            )

        messages.success(request, 'Profile updated successfully')
        return redirect('/customerProfile')

    # If it's not a POST request, render the update form with existing data
    return render(request, 'CUSTOMER/updateCustomer.html', {'data': data})


# ---------------CHAT-----------------------------------------

def chat(request):
    uid = request.session["uid"]
    name = ""
    artistData = Customer.objects.all()
    id = request.GET.get("id")
    getChatData = Chat.objects.filter(
        Q(sellerid__loginId=uid) & Q(customerid=id))
    current_time = dt.now().time()
    formatted_time = current_time.strftime("%H:%M")
    userid = Seller.objects.get(loginId=uid)
    if id:
        customerid = Customer.objects.get(id=id)
        name = customerid.firstName + " " + customerid.lastName
        print(
            name, 'userid================================================================')
    if request.POST:
        message = request.POST["message"]
        sendMsg = Chat.objects.create(
            sellerid=userid, message=message, customerid=customerid, time=formatted_time, utype="SELLER")
        sendMsg.save()
    return render(request, "SELLER/chat.html", {"artistData": artistData, "getChatData": getChatData, "customerid": name, "id": id})


def reply(request):
    uid = request.session["uid"]
    name = ""
    userData = Seller.objects.all()
    id = request.GET.get("id")
    print(id, "++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")
    getChatData = Chat.objects.filter(
        Q(customerid__loginId=uid) & Q(sellerid=id))
    current_time = dt.now().time()
    formatted_time = current_time.strftime("%H:%M")
    customerid = Customer.objects.get(loginId=uid)
    if id:
        userid = Seller.objects.get(id=id)
        name = userid.firstName
    if request.POST:
        message = request.POST["message"]
        sendMsg = Chat.objects.create(
            sellerid=userid, message=message, customerid=customerid, time=formatted_time, utype="CUSTOMER")
        sendMsg.save()
    return render(request, "CUSTOMER/chat.html", {"userData": userData, "getChatData": getChatData, "userid": name, "id": id})




#-------------------------REFURIBISHMENT-----------------------------------#

def refurSignup(request):
    if request.POST:
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        email = request.POST['email']
        phone = request.POST['phone']
        place = request.POST['place']
        image = request.FILES["image"]
        password = request.POST['password']

        log = Login.objects.create_user(
            username=email,
            password=password,
            view_password=password,
            is_active=0,
            user_type='refurbishment')
        log.save()
        reguser = Refurbishment.objects.create(loginId=log,firstName=firstName,lastName=lastName,email=email,phone=phone,place=place,image=image )
        reguser.save()
        messages.success(request, "Registration Successful Wait For Approval")
        return redirect('/login')
    return render(request, 'signup.html')

def refurHome(request):
    return render(request,'REFURIBISHMENT/refurHome.html')

def refurProfile(request):
    uid = request.session['uid']
    data = Refurbishment.objects.filter(loginId=uid)
    return render(request, 'REFURIBISHMENT/refurProfile.html', {'data': data})

def updateRefur(request):
    uid = request.session.get('uid')
    data = Refurbishment.objects.filter(loginId=uid)

    if request.method == 'POST':
        
        firstName = request.POST['firstName']
        lastName = request.POST['lastName']
        phone = request.POST['phone']
        place = request.POST['place']

        
        if 'image' in request.FILES:
            image = request.FILES['image']

            data = Seller.objects.get(loginId=uid)
            data.firstName = firstName
            data.lastName = lastName
            data.phone = phone
            data.place = place
            data.image = image
            data.save()
        else:
           
            Refurbishment.objects.filter(loginId=uid).update(
                firstName=firstName,
                lastName=lastName,
                phone=phone,
                place=place
            )

        messages.success(request, 'Profile updated successfully')
        return redirect('/refurProfile')

   
    return render(request, 'REFURIBISHMENT/updateRefur.html', {'data': data})


def viewRepair(request):
    data=Repair.objects.all()
    return render(request,'REFURIBISHMENT/viewRepair.html',{'data':data})


def bill(request):
    id = request.GET.get('id')
    data = Repair.objects.get(id=id)
    print(data.amount,"<<<-------------------amount")
    if data.amount != '0':
            messages.info(request,"The bill already Generated..")
            return redirect('/viewRepair')

    if request.method == 'POST':
        amount = request.POST.get('amount')
        
        if not amount.isdigit():
            messages.error(request, "Please enter a valid numeric amount.")
            return render(request, 'REFURIBISHMENT/bill.html', {'data': data})
        data.amount = amount
        data.status = "Billed"
        data.save()
        messages.success(request, f"Bill generated successfully with amount {amount}.")
        return redirect('/viewRepair')

    return render(request, 'REFURIBISHMENT/bill.html', {'data': data})



def paid(request):
    data=Repair.objects.filter(status="Paid")
    return render(request,'REFURIBISHMENT/paid.html',{'data':data})

def history(request):
    id=request.GET.get('id')
    data=Repair.objects.filter(id=id)
    return render(request,'REFURIBISHMENT/history.html',{'data':data})



#chat
