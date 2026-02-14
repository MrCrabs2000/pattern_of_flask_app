from flask import redirect, render_template
from flask_login import current_user

from configs.configs import app
from routs.routs import register_all_blueprints


register_all_blueprints(app)


@app.route('/')
def main():
    if current_user.is_authenticated:
        return render_template('main.html')
    return redirect('/login')


if __name__ == '__main__':
    app.run(debug=True)