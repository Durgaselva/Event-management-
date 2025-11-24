from flask import Flask, flash, render_template, request, session, redirect, url_for
from random import randint

from datetime import date
import os
from werkzeug.utils import secure_filename
UPLOAD_FOLDER = 'static/'


app=Flask(__name__)
app.secret_key = 'alumini'

import sqlite3 as lite
import sys


app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/logout')
def logout():
    # remove the username from the session if it is there
    session.pop('susername', None)
    session.pop('sadminname', None)
    session.clear()
    return redirect(url_for('index'))   

@app.route('/send', methods=['GET','POST']) 
def send():
    if request.method == 'POST':
        uname = request.form['uname']
        session['username'] = request.form['uname']
        upass = request.form['upass']
        return render_template('login.html',uname=uname, upass=upass)
        
    return render_template('index.html')
    
@app.route('/showSignUp', methods=['GET','POST'])
def showSignUp():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']
        pno = request.form['pno']
        name = request.form['name']
        yclass = request.form['sclass']
        dept = request.form['dept']
        
        #print username,password,email,pno,name,dob,address,adharno,rcno,gender,desig,fathername,city,district,job,monincome
                 
        conn = lite.connect('system.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO reg (username,password,email,pno,name,yclass,dept) VALUES('"+username+"','"+password+"','"+email+"','"+pno+"','"+name+"','"+yclass+"','"+dept+"')")
        conn.commit()
        return redirect(url_for('index'))
    
    return render_template('signup.html')   
    
@app.route('/addquestion', methods=['GET','POST'])
def addquestion():
    if request.method == 'POST':
        
        regarding = request.form['regarding']
        sname = request.form['sname']
        qtitle = request.form['qtitle']
        qdescp = request.form['qdescp']
        
        conn = lite.connect('system.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO question (sname,regarding,qtitle,qdescp,reply) VALUES('"+sname+"','"+regarding+"','"+qtitle+"','"+qdescp+"','')")
        conn.commit()
        return redirect(url_for('viewquestion'))
    
    return render_template('addquestion.html')

@app.route('/viewquestion', methods=['GET','POST'])
def viewquestion():
        
    conn = lite.connect('system.db')
    cursor = conn.cursor()  
    cursor.execute("select sname,regarding,qtitle,qdescp,reply from question")
    rows = cursor.fetchall()
        
    return render_template('viewquestion.html', data = rows)
    
@app.route('/viewquestion1', methods=['GET','POST'])
def viewquestion1():
    
    if request.method == 'POST':
        
        qid = request.form['qid']
        reply = request.form['reply']
        


        conn = lite.connect('system.db')
        cursor = conn.cursor()
        print("UPDATE question set reply='"+reply+"' where qid='"+qid+"'")
        cursor.execute("UPDATE question set reply='"+reply+"' where qid='"+qid+"'")
        conn.commit()
        return redirect(url_for('viewquestion'))
    else:
                
        conn = lite.connect('system.db')
        cursor = conn.cursor()      
        cursor.execute("select sname,regarding,qtitle,qdescp,qid from question")
        rows = cursor.fetchall()
        
        return render_template('viewquestion1.html', data = rows)   
    
        
@app.route('/addfunction', methods=['GET','POST'])
def addfunction():
    if request.method == 'POST':
        
        fname = request.form['fname']
        fdescp = request.form['fdescp']
        fdate = request.form['fdate']
        dept = request.form['dept']
        loc = request.form['loc']


        conn = lite.connect('system.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO function (fname,fdescp,fdate,dept,loc) VALUES('"+fname+"','"+fdescp+"','"+fdate+"','"+dept+"','"+loc+"')")
        conn.commit()
        return redirect(url_for('viewfunction'))
    
    return render_template('addfunction.html')

@app.route('/viewfunction', methods=['GET','POST'])
def viewfunction():
        
    conn = lite.connect('system.db')
    cursor = conn.cursor()      
    cursor.execute("select fname,fdescp,fdate,dept,loc from function")
    rows = cursor.fetchall()
        
    return render_template('viewfunction.html', data = rows)
    
    
    
@app.route('/', methods=['GET','POST'])     
def index():
    if request.method == 'POST':
        uname = request.form['uname']
        upass = request.form['upass']
        
        conn = lite.connect('system.db')
        cursor = conn.cursor()
        cursor.execute("select COUNT(*),username,password from reg where username = '"+uname+"' and password='"+upass+"'")
        count = cursor.fetchone()[0]
        cdate= str(date.today())
        
        if count > 0:
            session['susername']='user'
            sname=request.form['uname']
            session['lname']=sname
            
            conn = lite.connect('system.db')
            cursor = conn.cursor()
            
            cursor.execute("select fname,fdescp,fdate,dept from function")
            rows = cursor.fetchall()
        
            return render_template('viewfunction.html', data = rows)
    
            
        else: 
            return render_template('trest.html')        

    return render_template('index.html')
    
    

@app.route('/admin', methods=['GET','POST'])
def admin():
    if request.method == 'POST':
        uname = request.form['uname']
        upass = request.form['upass']
        if request.form['uname']=='admin':
            session['sadminname']='admin'
        return redirect(url_for('addfunction'))
        
    return render_template('admin.html')
    

    
                
        
if __name__=="__main__":
    app.debug = True
    app.run()
    app.run(debug = True)
