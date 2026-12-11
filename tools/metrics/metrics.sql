-- Public sustainability metrics for phoniq.no/baerekraft. Read-only.
-- Run nightly on de-fal-phoniq01 by phoniq-metrics.timer; writes one JSON object.
select json_build_object(
  'updated', to_char(now() at time zone 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"'),
  'lyttetimer', (select count(*) from analytics.sensor_state where state = 'deployed'),
  'lyttetimer_siden', (select to_timestamp(min(hour_epoch))::date from analytics.sensor_state),
  'torr_ukjent_timer', (select count(*) from analytics.sensor_state where state <> 'deployed'),
  'lok24', (select count(distinct mission_id) from analytics.sensor_state
            where state = 'deployed' and hour_epoch > extract(epoch from now() - interval '48 hours')),
  'foringstimer', (select round(sum(s) / 3600.0) from (select (select sum(x) from unnest(on_seconds) x) s from analytics.feeding_minutes) q),
  'foringsdager', (select count(distinct day) from analytics.feeding_minutes),
  'fisk_telt', (select coalesce(sum(n_fish), 0) from lice_counts where withdrawn_at is null),
  'velferd_scoret', (select count(*) from lice_fish_counts where coalesce(forsteinntrykk, ryggradsdeformitet, avmagring, skjelltap, hudblodning, kroppssar, snutesar, oyeskade, gjellestatus, finnestatus)::text is not null),
  'foringsstopp_foreslatt', (select count(*) from journal.proposals where kind = 'foringsstopp'),
  'fartoy_hendelser', (select count(*) from journal.proposals where kind = 'fartoy')
);
