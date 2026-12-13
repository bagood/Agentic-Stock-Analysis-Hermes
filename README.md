# Set up Hermes Agent with Docker Compose

Run these commands from the directory containing `compose.yaml`. You’ll need a running Docker engine, Docker Compose v2, and access to a model provider. If you want to use a messaging platform, have its bot credentials ready for the setup wizard.

## 1. Pull the Hermes image

The repository’s `.env` sets `HERMES_IMAGE` to a pinned image. Keep that value to use the same build. If the file is missing, create it with `HERMES_IMAGE=nousresearch/hermes-agent:latest` to use the official stable channel.

```sh
docker compose config --quiet
docker compose pull agentic-stock-analysis-hermes
```

## 2. Configure Hermes

Run the setup wizard in a one-off container. Select a provider and model, enter an API key or sign in when prompted, and configure a messaging platform if you plan to use the gateway for chat. Hermes saves the settings and credentials in the named volume mounted at `/opt/data`. The same volume is available to the gateway and later CLI sessions. [Hermes Docker setup](https://hermes-agent.nousresearch.com/docs/user-guide/docker)

```sh
docker compose run --rm agentic-stock-analysis-hermes setup
```

## 3. Enable the browser UI

Run this block once after setup. Compose forwards localhost port `9121` to the Webapp on container port `9120`. Keep the generated password for the browser login. If you already configured a sign-in provider, skip the username and password commands. If you’re switching an existing setup to port `9121`, set `webapp.public_url` using the command below, then recreate the gateway in step 4. [Hermes Docker Webapp setup](https://hermes-agent.nousresearch.com/docs/user-guide/docker#running-the-webapp)

```sh
service=agentic-stock-analysis-hermes
docker compose run --rm "$service" config set webapp.enabled true
docker compose run --rm "$service" config set webapp.host 0.0.0.0
docker compose run --rm "$service" config set webapp.port 9120
docker compose run --rm "$service" config set webapp.public_url http://127.0.0.1:9121

webapp_password="$(openssl rand -hex 16)"
docker compose run --rm "$service" config set HERMES_DASHBOARD_BASIC_AUTH_USERNAME admin
docker compose run --rm "$service" config set HERMES_DASHBOARD_BASIC_AUTH_PASSWORD "$webapp_password"
printf 'Hermes Webapp password: %s\n' "$webapp_password"
unset webapp_password
```

## 4. Start Hermes and open the UI

Start the gateway, recreating the container if it was already running so it loads the Webapp settings.

```sh
docker compose up -d --force-recreate agentic-stock-analysis-hermes
```

Open [http://127.0.0.1:9121](http://127.0.0.1:9121) and sign in as `admin` with the password from step 3, or use your existing sign-in provider. Start a chat to verify the UI can reach your configured model. If the page doesn’t load after a few seconds, check the Webapp status and container logs.

```sh
docker compose exec agentic-stock-analysis-hermes hermes webapp --status
docker compose logs --tail=100 agentic-stock-analysis-hermes
```

If you also configured a messaging platform, send the bot a message there to verify that it can reply.

## Use terminal chat

Start the gateway in step 4, then open chat inside the running service container. For terminal-only use, you can skip step 3 and start the gateway with `docker compose up -d agentic-stock-analysis-hermes`.

```sh
docker compose exec agentic-stock-analysis-hermes hermes chat
```

Send a short prompt to verify the model connection, then exit with `/quit`. Hermes CLI chat connects to the gateway over a local WebSocket. A one-off `docker compose run` container has its own loopback interface, which can cause a gateway connection failure even when it shares the Hermes data volume. [Hermes CLI guide](https://hermes-agent.nousresearch.com/docs/user-guide/cli)

## Ask about stock reports

The gateway startup creates the `stock-analysis-qa` profile from the default Hermes profile on first run. At each startup it syncs [agentSoul.md](agentSoul.md) to the profile's `SOUL.md`, so edit `agentSoul.md` to update its behavior. The profile reads the reports generated in the upside analysis and entry strategy output directories.

Select `stock-analysis-qa` in the Webapp's agent selector, or open it from the terminal.

```sh
docker compose exec -u hermes agentic-stock-analysis-hermes hermes -p stock-analysis-qa chat
```

For example, ask “What would confirm an entry for BBCA in its latest 5-session report?”

## Stop the service

```sh
docker compose down
```

This keeps your settings and session history in the named volume. Adding `--volumes` deletes that stored data.
