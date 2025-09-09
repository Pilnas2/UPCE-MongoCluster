# Makefile pro MongoDB sharded cluster s/bez autentizace

KEYFILE=mongo-keyfile
ENV=.env

.PHONY: all setup-keyfile start-no-auth init-auth start-auth clean restart-auth

all: setup-keyfile start-no-auth init-auth start-auth

setup-keyfile:
	sudo openssl rand -base64 756 > $(KEYFILE)
	sudo chmod 400 $(KEYFILE)
	sudo chown 999:999 $(KEYFILE)

start-no-auth:
	@sed -i 's/^AUTH=.*/AUTH=disabled/' $(ENV)
	docker compose down -v
	docker compose up -d
		sleep 60

init-auth:
	@sed -i 's/^AUTH=.*/AUTH=enabled/' $(ENV)

start-auth:
	docker compose up -d

clean:
	docker compose down -v
	@rm -f $(KEYFILE)

restart-auth:
	@sed -i 's/^AUTH=.*/AUTH=enabled/' $(ENV)
	docker compose down -v
	docker compose up -d    

stop-node:
	docker stop shard1a

start-node:
	docker start shard1a

restart-node:
	docker restart shard1a
