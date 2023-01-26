# The Northcoders Data Engineering Tech Test

Hello and welcome to the tech test! 

This test is designed to test your knowledge of Python, and your ability to get to grips with unfamiliar material.

First of all, understand that _it is unlikely that you will get through all the tasks in the allotted time_. It is much better that you complete good work on some of the tasks than rushing through all of them.

The scenario is that you have been asked to work on an API which lists Northcoders merchandise sales. The work is partially completed, including a comprehensive specification. In particular, the previous developer says that the following endpoints have been implemented:
```
/categories
/products
/users/{user_id}/sales/average_spend
```
Unusually for Northcoders, the developer in question was a bit sloppy. There is at least one failing test, and at least one of those endpoints he has implemented is not fully functioning yet.

So, your tasks are:
1. Fix any failing tests.
1. Identify any lack of functionality in the implemented endpoints and fix it.
1. Implement the remaining endpoints.

The API is created with the [Flask](https://flask.palletsprojects.com/en/2.2.x/quickstart/#a-minimal-application) library, but it also uses the [Connexion](https://connexion.readthedocs.io/en/latest/index.html) library to define the API routes from a [Swagger](https://swagger.io/docs/specification/about/) specification. 

If all of that sounds horrifying, or even it it doesn't, you may find [this article](https://realpython.com/flask-connexion-rest-api/) on Real Python to be helpful.

## Notes and Hints
1. As stated above, concentrate less about getting all of it done and more on the quality of what you do - testing, code quality and documentation are all important.
1. If you do run short on time, have a think about how you would approach the remaining tasks as you may be asked about this.
1. Think also about "what next?". What happens after you have written an API that works locally?

Start by reading `README.md` and getting the server working. 

Good luck!