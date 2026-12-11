#!/usr/bin/env bash
# Nightly: read the public sustainability numbers from the receiver database
# (read-only, metrics.sql) and publish them as phoniq.no/metrics.json by
# committing to tmlunde/unheardheard with a deploy key that can write to that
# repo only. Installed on de-fal-phoniq01 as phoniq-metrics.service/.timer.
# Commits only when a number changed, so the repo gets no empty nightly churn.
# Runs from installed copies in /usr/local/lib/phoniq-metrics, never from the
# clone: a push to the website repo must not become root code on this host.
# To change it: edit here, then copy update.sh and metrics.sql over by hand.
set -euo pipefail
DIR=/var/lib/phoniq-metrics
REPO=$DIR/repo
export GIT_SSH_COMMAND="ssh -i $DIR/deploy_key -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"

[ -d "$REPO/.git" ] || git clone -q --depth 1 git@github.com:tmlunde/unheardheard.git "$REPO"
cd "$REPO"
git fetch -q --depth 1 origin main && git reset -q --hard origin/main

docker exec -i phoniq-receiver-postgres-1 psql -U phoniq -d phoniq -At -v ON_ERROR_STOP=1 \
  < /usr/local/lib/phoniq-metrics/metrics.sql | python3 -I -c 'import json,sys;print(json.dumps(json.load(sys.stdin),ensure_ascii=False,indent=1))' > /tmp/phoniq-metrics.json

strip() { grep -v '"updated"' "$1" 2>/dev/null || true; }
if [ "$(strip /tmp/phoniq-metrics.json)" = "$(strip metrics.json)" ]; then echo "no change"; exit 0; fi
cp /tmp/phoniq-metrics.json metrics.json
git -c user.name="phoniq-metrics" -c user.email="ops@phoniq.no" commit -q -m "metrics: nightly numbers from phoniq01" metrics.json
git push -q origin HEAD:main
echo "published: $(grep -E 'lyttetimer"|fisk_telt' metrics.json | tr -d ' \n')"
