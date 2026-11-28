"""
URL configuration for retrobid project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path
from myapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index),
    path('customerSignup/',views.customerSignup),
    path('sellerSignup/',views.sellerSignup),
    path('login/',views.login),

#---------------ADMIN----------------------------------------------------------------
    path('adminHome/',views.adminHome),
    path('adminFeedback/',views.adminFeedback),
    path('adminViewProduct/',views.adminViewProduct),
    path('approveProduct/',views.approveProduct),
    path('deleteProduct/',views.deleteProduct),
    
    # customers
    path('customerList/',views.customerList),
    path('approveCustomer/',views.approveCustomer),
    path('deleteCustomer/',views.deleteCustomer),
    
    
    # seller
    path('sellerList/',views.sellerList),
    path('approveSeller/',views.approveSeller),
    path('deleteSeller/',views.deleteSeller),
   #Refur
    path('refuribishmentList/',views.refuribishmentList),
    path('approveRefur/',views.approveRefur),
    path('deleterefur/',views.deleterefur),



#---------------CUSTOMER----------------------------------------------------------------
    path('customerHome/',views.customerHome),
    path('customerFeedback/',views.customerFeedback),
    path('customerProfile/',views.customerProfile),
    path('updateCustomer/',views.updateCustomer),
    path('cusViewProducts/',views.cusViewProducts),
    path('placeBid/',views.placeBid),
    path('reply/',views.reply),
    path('cusBids/',views.cusBids),
    path('pay/',views.pay),
    path('payment/',views.payment),
    
    
    
#---------------SELLER----------------------------------------------------------------
    path('sellerHome/',views.sellerHome),
    path('sellerFeedback/',views.sellerFeedback),
    path('sellerProfile/',views.sellerProfile),
    path('updateSeller/',views.updateSeller),
    path('chat/',views.chat),
                                        #Products
    path('addProduct/',views.addProduct),
    path('viewProduct/',views.viewProduct),
    path('viewBids/',views.viewBids),
    path('declare_winner/',views.declare_winner),
                                        #History
    path('bidHistory/',views.bidHistory),
    path('proRepair',views.proRepair),
    path('repairForm',views.proRepair),
    path('viewRepairedPro',views.viewRepairedPro),
    path('makepayment',views.makepayment),
    path('viewbill',views.viewbill),

    #REFURIBISHMENT
    path('refurSignup',views.refurSignup),
    path('refurHome',views.refurHome),
    path('viewRepair',views.viewRepair),
    path('bill',views.bill),
    path('history',views.history),
    path('paid',views.paid),
    path('refurProfile',views.refurProfile),
    path('updateRefur',views.updateRefur),

    
                                        
]
