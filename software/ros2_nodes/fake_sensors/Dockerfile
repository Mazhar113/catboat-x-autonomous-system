FROM ros:humble-ros-base
WORKDIR /app
COPY . /app
RUN apt-get update && apt-get install -y python3-pip && pip3 install -r requirements.txt || true
CMD ["python3", "fake_sensors_node.py"]
