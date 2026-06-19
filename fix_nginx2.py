with open("/www/server/nginx/conf/nginx.conf") as f:
    conf = f.read()

# Comment out the broken SSL server block (nginx has no ssl module)
old = """    # HTTPS for ir.hwarkm.com
    server {
        listen       443 ssl;
        server_name  ir.hwarkm.com;

        ssl_certificate      /etc/nginx/ssl/ir.hwarkm.com.crt;
        ssl_certificate_key  /etc/nginx/ssl/ir.hwarkm.com.key;
        ssl_session_cache    shared:SSL:1m;
        ssl_session_timeout  5m;
        ssl_ciphers  HIGH:!aNULL:!MD5;
        ssl_prefer_server_ciphers  on;

        location / {
            root   /home/www/irweb;
            index  index.html;
            try_files $uri $uri.html $uri/ /index.html;
        }
        location /video/stream {
            proxy_pass http://100.108.125.114:8080/stream;
            proxy_http_version 1.1;
            proxy_buffering off;
            proxy_set_header Connection "";
        }
    }"""

new = """    # HTTPS disabled - nginx compiled without ssl module
    # All HTTPS handled by CDN/proxy. HTTP block above serves content directly."""

conf = conf.replace(old, new)
with open("/www/server/nginx/conf/nginx.conf", "w") as f:
    f.write(conf)
print("SSL block commented out")
