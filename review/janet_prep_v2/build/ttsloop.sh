#!/bin/bash
cd /home/claude/work_janet2
for i in $(seq 1 200); do
  n=$(python3 -c "import json,os;print(sum(not os.path.exists('tts/out/%s.wav'%e[0]) for e in json.load(open('lines.json'))))")
  [ "$n" = "0" ] && break
  while [ $(free -m | awk '/Mem:/{print $7}') -lt 4700 ]; do sleep 10; done
  flock /tmp/tts.lock nice -n 5 /home/claude/tts_shared/bin/python gen.py 7 >> gen.log 2>&1
  sleep 5
done
echo LOOPDONE >> gen.log
