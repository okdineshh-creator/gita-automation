#!/bin/bash
# If a render is using all 20 free GitHub machines this waits its turn (up to 15 min).
# listen.sh FILE (mp4, wav, m4a): proves the voice can be heard over the music. A free GitHub job transcribes the mix and this prints every line it heard.
set -e; R=okdineshh-creator/gita-automation; F=$(realpath "$1"); U=$(git -C "$(dirname "$0")" remote get-url origin); T=$(mktemp -d); cd "$T"; git init -q -b lab-listen; git remote add origin "$U"; git config user.name gita-engine; git config user.email "41898282+github-actions[bot]@users.noreply.github.com"; mkdir -p .github/workflows; ffmpeg -v error -y -i "$F" -vn -ac 1 -c:a aac -b:a 96k mix.m4a
cat > .github/workflows/listen.yml <<'Y'
name: listen
on: {push: {branches: [lab-listen]}}
jobs:
  listen:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: {python-version: "3.12"}
      - run: |
          sudo apt-get install -y -qq ffmpeg > /dev/null; pip install -q faster-whisper
          python - <<'P'
          from faster_whisper import WhisperModel
          import subprocess,numpy as np
          a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','mix.m4a','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
          s,_=WhisperModel('small.en',device='cpu',compute_type='int8').transcribe(a,language='en',word_timestamps=True,condition_on_previous_text=False)
          for x in s: print('SAID %6.2f  %s'%(x.start,x.text.strip()),' (sure %d%%)'%(100*sum(w.probability for w in x.words)/max(1,len(x.words))))
          P
Y
git add -A; git commit -qm "listen check"; S=$(git rev-parse HEAD); git push -qf origin lab-listen 2>/dev/null; for k in $(seq 1 110); do sleep 8; J=$(gh api "repos/$R/actions/runs?branch=lab-listen&head_sha=$S&per_page=1" -q '.workflow_runs[0]|[.id,.status]|@tsv' 2>/dev/null || true); [[ "$J" == *completed* ]] && break; done
I=$(gh api "repos/$R/actions/runs/${J%%$'\t'*}/jobs" -q '.jobs[0].id'); gh api "repos/$R/actions/jobs/$I/logs" | cut -c30- | grep -E "^SAID|Error" || echo "nothing heard"; rm -rf "$T"
