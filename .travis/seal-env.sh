#!/bin/bash
# Sourced from .travis.yml before_install; exports persist into the script phase.
# Travis has no openjdk7 anymore, so the JDK 7 leg uses a Zulu 7 tarball, and the
# image's Maven (3.9.x) cannot run on JDK 7, so every leg uses Maven 3.8.8.

if [ "$SEAL_JDK" = "7" ]; then
  BASE_CACERTS=$(find -L "$JAVA_HOME" -name cacerts | head -1)
  mkdir -p /tmp/zulu-jdk
  curl -fsSL https://cdn.azul.com/zulu/bin/zulu7.56.0.11-ca-jdk7.0.352-linux_x64.tar.gz \
    | tar -xz --strip-components=1 -C /tmp/zulu-jdk
  ZULU_CACERTS=$(find -L /tmp/zulu-jdk -name cacerts | head -1)
  cp "$BASE_CACERTS" "$ZULU_CACERTS"
  export JAVA_HOME=/tmp/zulu-jdk
  export PATH="$JAVA_HOME/bin:$PATH"
  export MAVEN_OPTS="-Dhttps.protocols=TLSv1.2 -XX:MaxPermSize=512m"
fi

curl -fsSL https://archive.apache.org/dist/maven/maven-3/3.8.8/binaries/apache-maven-3.8.8-bin.tar.gz \
  | tar -xz -C /tmp
export M2_HOME=/tmp/apache-maven-3.8.8
export PATH="$M2_HOME/bin:$PATH"

java -version
mvn -version
