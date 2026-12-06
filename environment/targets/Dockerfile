# Practice targets for the labs: TLS servers (openssl s_server) and SSH servers.
# Throwaway, lab-only containers. Never expose them outside your own machine.
ARG DEBIAN_IMAGE=debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0
FROM ${DEBIAN_IMAGE}
ARG SNAPSHOT=20261205T000000Z
RUN set -eux; \
    rm -f /etc/apt/sources.list.d/debian.sources; \
    { \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${SNAPSHOT} trixie main"; \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${SNAPSHOT} trixie-updates main"; \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian-security/${SNAPSHOT} trixie-security main"; \
    } > /etc/apt/sources.list; \
    apt-get update; \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates openssl openssh-server; \
    rm -rf /var/lib/apt/lists/*; \
    useradd -m -s /bin/bash student; \
    usermod -p '*' student; \
    mkdir -p /run/sshd
COPY make-certs.sh start-tls.sh start-ssh.sh /usr/local/bin/
COPY sshd_config_pq sshd_config_legacy /etc/ssh/
RUN chmod +x /usr/local/bin/*.sh
