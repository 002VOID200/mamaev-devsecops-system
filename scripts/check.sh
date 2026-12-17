#!/bin/bash

BASE="http://localhost:8080"
FAIL=0

check() {
    local name="$1" expected="$2" actual="$3"
    if [ "$actual" = "$expected" ]; then
        echo "PASS: $name"
    else
        echo "FAIL: $name (expected $expected, got $actual)"
        FAIL=1
    fi
}

code=$(curl -s -o /dev/null -w "%{http_code}" $BASE/api/motorists)
check "GET /api/motorists" "200" "$code"

code=$(curl -s -o /dev/null -w "%{http_code}" $BASE/unknown)
check "404 unknown path" "404" "$code"

code=$(curl -s -o /dev/null -w "%{http_code}" $BASE/api/unknown)
check "404 /api/unknown" "404" "$code"

resp=$(curl -s -X POST $BASE/api/motorists \
  -H "Content-Type: application/json" \
  -d '{"fullName":"Check Script","phone":"+70000000000"}')
if echo "$resp" | grep -q '"id"'; then
    echo "PASS: POST /api/motorists"
else
    echo "FAIL: POST /api/motorists ($resp)"
    FAIL=1
fi

codes=$(for i in $(seq 1 20); do curl -s -o /dev/null -w "%{http_code}\n" $BASE/api/motorists & done; wait)
if echo "$codes" | grep -q "429"; then
    echo "PASS: rate limit 429"
else
    echo "FAIL: rate limit (no 429 found)"
    FAIL=1
fi

sleep 2
upstreams=$(for i in $(seq 1 4); do
  curl -s --no-keepalive -D - -o /dev/null $BASE/api/parking-sessions \
    | grep -a "X-Upstream:" | sed 's/.*X-Upstream: //' | tr -d '\r'
done | sort -u | grep -c ":8082")

if [ "$upstreams" -ge 2 ]; then
    echo "PASS: two upstreams ($upstreams)"
else
    echo "FAIL: upstreams (only $upstreams)"
    FAIL=1
fi

if [ $FAIL -eq 0 ]; then
    echo "=== ALL CHECKS PASSED ==="
    exit 0
else
    echo "=== SOME CHECKS FAILED ==="
    exit 1
fi
