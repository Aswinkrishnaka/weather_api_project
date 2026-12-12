from flask import Flask ,render_template ,request,url_for,session,flash,redirect
app=Flask(__name__)
#pip install 

# @app.route('/')
# def home():
#     return "hello, flask !!!!"

# @app.route('/about')
# def about():
#     return "this is the about page"


# @app.route('/index')
# def index():
#     return render_template('index_1.html')

# @app.route('/user/<name>')
# def greet(name):
#     return f"Hello, {name}!!"

# @app.route('/square/<int:num>')
# def square(num):
#     return f"square of {num} is :{num*num}"

# @app.route('/price/<float:amount>')
# def price(amount):
#     return f"price after tax:{amount*1.18:.2f}"

# @app.route('/marks/<subject>/<int:score>')
# def marks(subject ,score):
#     if score>=90:
#         grade="A"
#     elif score >=75:
#         grade="B"
#     else :
#         grade="C" 
#     return f"Subject:{subject},Score:{score}, Grade:{grade}"           

# @app.route('/file/<path:filepath>')
# def show_path(filepath):
#     return f'you asked for file:{filepath}'

# @app.route('/search')
# def search():
#     query=request.args.get('q','nothing')
#     return f'You searched for:{query}'

# @app.route('/home')
# def hello():
#     return render_template('home.html',username='Aswin',is_admin=True)

# @app.route('/report')
# def report():
#     student={"name": "Aswin", "marks": [90,90,95] }
#     return render_template('report.html',student=student)

# @app.route('/form',methods=['GET','POST'])
# def form():
#     if request.method=='POST':
#         name=request.form['name']
#         email=request.form['email']
#         age=request.form['age']
#         gender=request.form.get('gender')
#         course=request.form.get('course')
#         subscribe=request.form.get('subscribe')

#         return render_template('result.html',
#                                name=name,
#                                email=email,
#                                age=age,
#                                gender=gender,
#                                course=course,
#                                subscribe=subscribe)
#     return render_template('form_1.html')

app.secret_key='classroom_secret_key' #required for session management
users={}  # {username  : "password"}

@app.route('/')
def home():
    if 'username' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username=request.form['username']
        password=request.form['password']
        confirm=request.form['confirm']

        if username in users:
            flash('username already exist.Try logging in.')
            return redirect(url_for('register'))
        if password != confirm:
            flash('Passwords do not match')
            return redirect(url_for('register'))

        users[username]=password
        flash('Register successful ! Please log in.')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=="POST":
        username=request.form['username']
        password=request.form['password']

        if username in users and users[username]==password:
            session['username']= username
            flash(f'Welcome back,{username}!')
            return redirect(url_for('dashboard'))
        else :
            flash('Invalid username and password.')
            return redirect(url_for('login'))

        
    return render_template('login.html')    

@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        flash('Please log in first.')
        return redirect(url_for('login'))
    return render_template("dashboard.html",username=session['username'])

@app.route('/logout')
def logout():
    session.pop('username',None)
    flash('You have been logged out.')
    return redirect(url_for('login'))




if __name__=='__main__':
    app.run(debug=True)
