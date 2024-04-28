#!/bin/sh
sudo docker build -t personalsite .
sudo docker run -p 1313:1313 personalsite