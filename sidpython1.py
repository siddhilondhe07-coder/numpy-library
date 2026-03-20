
# coding: utf-8

# In[1]:


i=1
while i<=5:
    print(i)
    i=i+1
    


# In[5]:


for i in range(1,11):
 print(i)


# In[11]:


s=[1,2,'t',3]
for i in s:
    print(i)


# In[18]:


s=int(input("enter a number:"))
if s>=0:
  print("positive number")
else:
  print("negativenumber")
    


# In[36]:


for i in range(3):
    s=int(input("enter a number:"))

    if s>0:
      print("positive number")
    elif s==0:
      print("number is null")
    else:
      print("negativenumber")
    


# In[11]:


s=int(input("enter a value:"))
b=s*s
print(b)


# In[2]:


k=[1,3,'t',2.3,'true',7,8,-2,'fruits',6]
for i in range(10,21):
    b=i*i*i
    print("cube of numbers are:", i,"is " ,b)


# In[4]:


k=[1,3,'t',2.3,'true',7,8,-2,'fruits',6]
for i in range(21,898,4):
    b=i*i
    print("square of numbers are:", i,"is " ,b)


# In[5]:


k=[1,3,'t',2.3,'true',7,8,-2,'fruits',6]
for i in k:
    print(i)



# In[8]:


k=[1,3,'t',2.3,'true',7,8,-2,'fruits',6]
for i in range(4,10):
    print(k[i])


# In[9]:


k=[1,3,'t',2.3,'true',7,8,-2,'fruits',6]
for i in range(4,10):
    print(k[i])


# In[14]:


for i in range(27,10001,2):
    square=i*i
    print("square is:",square)


# In[22]:


for i in range(28,10001,8):
    square=i*i
    print("square of", i ,"is" ,square)

