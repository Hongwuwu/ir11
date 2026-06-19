with open("/www/server/nginx/conf/nginx.conf") as f:
    conf = f.read()

old = """    # HTTP redirect to HTTPS for ir.hwarkm.com
    server {
        listen       80;
        server_name  ir.hwarkm.com;
        return 301 https://$host$request_uri;
    }"""

new = """    # HTTP server for ir.hwarkm.com
    server {
        listen       80;
        server_name  ir.hwarkm.com;

        location / {
            root   /home/www/irweb;
            index  index.html;
            try_files $uri $uri.html $uri/ /index.html;
        }
        location /api/ {
            proxy_pass http://127.0.0.1:8001;
            proxy_http_version 1.1;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
        }
        location /ws/ {
            proxy_pass http://127.0.0.1:8001;
            proxy_http_version 1.1;
            proxy_set_header Upgrade $http_upgrade;
            proxy_set_header Connection "upgrade";
            proxy_set_header Host $host;
        }
        location /video/stream {
            proxy_pass http://100.108.125.114:8080/stream;
            proxy_http_version 1.1;
            proxy_buffering off;
            proxy_set_header Connection "";
        }
    }"""

conf = conf.replace(old, new)
with open("/www/server/nginx/conf/nginx.conf", "w") as f:
    f.write(conf)
print("Config updated")
