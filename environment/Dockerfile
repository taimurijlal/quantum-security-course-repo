# Student toolbox for the Quantum Computing Security and Risk Masterclass labs.
#
# Everything is pinned so the labs behave the same way for every student:
#  - the base image is pinned by digest
#  - Debian packages come from snapshot.debian.org at a fixed date
#  - Python packages are pinned in requirements-toolbox.txt
#
# Versions this produces (checked by environment/verify.sh):
#   OpenSSL 3.5.10 (Debian 13 "trixie")   – ML-KEM, ML-DSA, SLH-DSA built in
#   OpenSSH client 10.6p2 (trixie-backports) – warns on non-post-quantum key exchange
#   nmap 7.95, testssl.sh 3.2.1, Python 3.13
ARG DEBIAN_IMAGE=debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0
FROM ${DEBIAN_IMAGE}

ARG SNAPSHOT=20261205T000000Z

RUN set -eux; \
    rm -f /etc/apt/sources.list.d/debian.sources; \
    { \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${SNAPSHOT} trixie main"; \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${SNAPSHOT} trixie-updates main"; \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian-security/${SNAPSHOT} trixie-security main"; \
      echo "deb [check-valid-until=no] http://snapshot.debian.org/archive/debian/${SNAPSHOT} trixie-backports main"; \
    } > /etc/apt/sources.list; \
    apt-get update; \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ca-certificates openssl coreutils grep sed less nano \
        nmap testssl.sh bsdextrautils dnsutils iputils-ping procps \
        python3 python3-venv tshark; \
    DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends -t trixie-backports \
        openssh-client; \
    rm -rf /var/lib/apt/lists/*

# Python tools for Labs 10 and 11, in a virtual environment.
COPY requirements-toolbox.txt /opt/requirements-toolbox.txt
RUN python3 -m venv /opt/venv \
 && /opt/venv/bin/pip install --no-cache-dir --upgrade pip==25.3 \
 && /opt/venv/bin/pip install --no-cache-dir -r /opt/requirements-toolbox.txt
ENV PATH="/opt/venv/bin:${PATH}"

# SSH client settings for the practice targets only (lab-only keys, no host-key prompts).
COPY toolbox/ssh_config_lab.conf /etc/ssh/ssh_config.d/50-lab-targets.conf

COPY verify.sh /usr/local/bin/verify.sh
RUN chmod +x /usr/local/bin/verify.sh

RUN useradd -m -s /bin/bash student
USER student
WORKDIR /home/student/work
CMD ["bash"]
