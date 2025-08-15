# S.R.S.D
*Some Random Server Dashboard*
<br /><br />
#### A basic Linux server administration dashboard, made in Python using Django.

#### Important Note:
This project is just starting out, and doesn't actually have
any features at the moment. It's a work-in-progress, and more
of a blank slate than a finished dashboard.

## Getting Started:
After cloning the repository and entering the directory, create a
new admin user by using<br />
```bash
python manage.py createsuperuser
```

Then follow the prompts to create your user, skipping email if you
so choose. Once done, start the web server by running
```bash
python manage.py runserver
```

The server's URl should spit out in the terminal, but it should
be `http://127.0.0.1:8000` by default. And you're ready to go!