# 1. BASE IMAGE: Start with an official, lightweight Python image. 
# This provides the Python interpreter and the necessary OS tools.
FROM python:3.11-slim

# 2. SET WORKING DIRECTORY: Define the home directory inside the container.
# All subsequent commands will execute from this path.
WORKDIR /app

# 3. COPY DEPENDENCIES: Copy the requirements file into the container.
# We do this first so Docker can use caching efficiently. If only the app code changes,
# it won't have to re-install the dependencies every time.
COPY requirements.txt .

# 4. INSTALL DEPENDENCIES: Install the libraries defined in requirements.txt.
# We use --no-cache-dir to keep the image size small.
RUN pip install --no-cache-dir -r requirements.txt

# 5. COPY APPLICATION CODE: Copy your main app files into the working directory.
# This includes app.py and any other necessary scripts (in this case, just app.py).
COPY app.py .

# 6. EXPOSE PORT: Inform Docker that the container will listen on this port.
# This is documentation; we still need to map the port when we run the container.
EXPOSE 5000

# 7. RUN COMMAND: Define the command to start the server when the container launches.
# This starts your Flask application.
CMD ["python", "app.py"]