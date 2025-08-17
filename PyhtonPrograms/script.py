'''A static attribute sometimes called as a class attribute
is an attribute that belongs to the class itself , not
to any specific instance of the class'''

'''We want to track no.of created
objects using a class'''

'''Static attribute exists on the class not on
instance of class so can be accessed by using 
<class_name>.<static_attribute> or 
<instance_name>.<static_attribute>
Therefore static attributes are shared attributes
across the class and all instances of that class'''

'''Static attributes are created
 outside of init method whereas instance attributes
 are created inside init method'''

class User:
    user_count =0  #static attribute

    def __init__(self,username,email): #instance att.
        self.username = username
        self.email = email
        User.user_count +=1 

    def display_user(self):
        print(f"Username:{self.username},Email: {self.email}")

    
user1 = User("Danny","Danny@gmail.com")
user2 = User("ichie","ichie@gmail.com")
user1.display_user()
user2.display_user()
print(User.user_count)