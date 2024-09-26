FROM python:3.8

WORKDIR /app
EXPOSE 5020

COPY ./requirements.txt ./requirements.txt
COPY app.py .

RUN pip3 install -r requirements.txt

COPY . .

CMD [ "python3", "app.py" ]
#CMD ["python3", "-m" , "flask", "run", "--host=0.0.0.0"]
