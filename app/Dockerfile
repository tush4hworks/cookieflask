FROM python:3.8

RUN apt-get update && \
    apt-get install --no-install-recommends -y \
        chromium \
        chromium-driver \
        nginx \
        vim \
        unzip \
        libpangocairo-1.0-0 \
        libx11-xcb1 \
        libxcomposite1 \
        libxcursor1 \
        libxdamage1 \
        libxi6 \
        libxtst6 \
        libnss3 \
        libcups2 \
        libgbm1 \
        libgbm-dev \
        libdrm2 \
        libxss1 \
        libxrandr2 \
        libasound2 \
        libatk1.0-0 \
        libgtk-3-0 && \
    rm -rf /var/lib/apt/lists/*

ENV CHROME_BIN=/usr/bin/chromium
ENV CHROME_DRIVER=/usr/bin/chromedriver

RUN pip install --upgrade pip

WORKDIR /cookieflask
COPY . /cookieflask
RUN pip install -r requirements.txt

EXPOSE 8080
CMD ["python3", "app.py"]
