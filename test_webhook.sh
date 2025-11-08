#!/bin/bash

# AllEars Webhook Test Script
# Usage: ./test_webhook.sh <HOME_ASSISTANT_IP>
# Example: ./test_webhook.sh 192.168.1.100

if [ -z "$1" ]; then
    echo "Usage: $0 <HOME_ASSISTANT_IP>"
    echo "Example: $0 192.168.1.100"
    exit 1
fi

HA_IP=$1
HA_PORT=${2:-8123}
WEBHOOK_URL="http://$HA_IP:$HA_PORT/api/allears/event"

echo "Testing AllEars webhook at: $WEBHOOK_URL"
echo "---"

# Test 1: Glass break event
echo "Test 1: Sending glass break event..."
RESPONSE=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d '{
    "flow_name": "Living Room",
    "sound_class": "glass_break",
    "timestamp": "2025-11-08T19:42:15Z",
    "action": "triggered"
  }')

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE" | cut -d: -f2)
BODY=$(echo "$RESPONSE" | grep -v "HTTP_CODE")

echo "Response: $BODY"
echo "HTTP Code: $HTTP_CODE"

if [ "$HTTP_CODE" == "200" ]; then
    echo "✓ Test 1 passed"
else
    echo "✗ Test 1 failed"
fi
echo "---"

# Test 2: Smoke alarm event
echo "Test 2: Sending smoke alarm event..."
RESPONSE=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d '{
    "flow_name": "Kitchen",
    "sound_class": "smoke_alarm",
    "timestamp": "2025-11-08T19:43:00Z",
    "action": "triggered"
  }')

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE" | cut -d: -f2)
BODY=$(echo "$RESPONSE" | grep -v "HTTP_CODE")

echo "Response: $BODY"
echo "HTTP Code: $HTTP_CODE"

if [ "$HTTP_CODE" == "200" ]; then
    echo "✓ Test 2 passed"
else
    echo "✗ Test 2 failed"
fi
echo "---"

# Test 3: Invalid JSON (should fail gracefully)
echo "Test 3: Sending invalid JSON (should return 400)..."
RESPONSE=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d 'invalid json')

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE" | cut -d: -f2)
BODY=$(echo "$RESPONSE" | grep -v "HTTP_CODE")

echo "Response: $BODY"
echo "HTTP Code: $HTTP_CODE"

if [ "$HTTP_CODE" == "400" ]; then
    echo "✓ Test 3 passed (correctly rejected invalid JSON)"
else
    echo "✗ Test 3 failed"
fi
echo "---"

# Test 4: Missing required fields (should fail)
echo "Test 4: Sending incomplete data (should return 400)..."
RESPONSE=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d '{
    "flow_name": "Test",
    "sound_class": "test"
  }')

HTTP_CODE=$(echo "$RESPONSE" | grep "HTTP_CODE" | cut -d: -f2)
BODY=$(echo "$RESPONSE" | grep -v "HTTP_CODE")

echo "Response: $BODY"
echo "HTTP Code: $HTTP_CODE"

if [ "$HTTP_CODE" == "400" ]; then
    echo "✓ Test 4 passed (correctly rejected incomplete data)"
else
    echo "✗ Test 4 failed"
fi
echo "---"

echo "Testing complete!"
echo ""
echo "Next steps:"
echo "1. Check Home Assistant logs at Settings → System → Logs"
echo "2. Go to Developer Tools → Events and listen for 'allears_event'"
echo "3. You should see the test events that were sent"
