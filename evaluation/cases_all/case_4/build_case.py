"""Build reference-only artifacts for the actual March 2020 Selma flood."""
import csv, hashlib, json, re
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
ROOT=Path(__file__).resolve().parent
DECISION="2020-03-06T11:00:00Z"
END="2020-03-10T11:00:00Z"
PLACE="Selma, Dallas County, Alabama"
VERSION="2.0-real-events"
def put(path, value):
    p=ROOT/path
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(value if isinstance(value,str) else json.dumps(value,indent=2)+"\n",encoding="utf-8")
def dt(v):
    return datetime.fromisoformat(v.replace("Z","+00:00"))
retrieved=json.loads((ROOT/"authoring/retrieval_times.json").read_text())
specs=[
("E1","1028","2020-03-06T10:28:00Z","2020-03-06T09:00:00Z","Latest Selma Flood Statement","Current observation, warning, forecast, conditional impacts and safety guidance"),
("E2","0526","2020-03-06T05:26:00Z","2020-03-06T04:00:00Z","Previous Selma Flood Statement","Earlier observation and forecast revision"),
("E3","0124","2020-03-06T01:24:00Z","2020-03-06T00:00:00Z","Earlier multi-gauge Alabama River Flood Statement","Station selection and superseded Selma forecast; contains other gauges")]
sources=[];rows=[];raw={}
for sid,stamp,issued,observed,title,role in specs:
    name=f"FLSBMX_20200306T{stamp}Z.txt"
    raw[sid]=(ROOT/"evidence/raw"/name).read_text()
    s={"id":sid,"title":title,"url":f"https://mesonet.agron.iastate.edu/api/1/nwstext/20200306{stamp}-KBMX-WGUS84-FLSBMX","local_path":"evidence/raw/"+name,"issued_utc":issued,"valid_start_utc":observed,"valid_end_utc":None,"retrieved_utc":retrieved[name],"role":role,"notes":"Issued by NOAA/NWS Birmingham; archived by Iowa Environmental Mesonet, a university host. The 2026 download is archival retrieval, not the original 2020 issuance. Original text is unchanged. An open-ended warning has no finite expiration in these products."}
    sources.append(s)
    section=raw[sid][raw[sid].index("/SELA1."):].split("LAT...LON")[0]
    rows.append({"source_id":sid,"issued_utc":issued,"gauge_id":"SELA1","observation_utc":observed,"observed_stage_ft":float(re.search(r"the stage was (\d+\.\d+) feet",section).group(1)),"forecast_stage_ft":float(re.search(r"near (\d+\.\d+) feet",section).group(1)),"flood_stage_ft":float(re.search(r"Flood stage is (\d+\.\d+) feet",section).group(1))})
current,previous,earlier=rows
assert [r["observed_stage_ft"] for r in rows]==[46.1,44.7,44.0]
assert [r["forecast_stage_ft"] for r in rows]==[51.5,51.4,51.9]
assert "Minor flooding is occurring and Moderate flooding is forecast." in raw["E1"]
assert "Additional rises may be possible" in raw["E1"]
assert all(dt(s["issued_utc"])<dt(DECISION) for s in sources)
assert (dt(END)-dt(DECISION)).total_seconds()==96*3600
assert dt(DECISION).astimezone(ZoneInfo("America/Chicago")).strftime("%H:%M %Z")=="05:00 CST"
assert dt(END).astimezone(ZoneInfo("America/Chicago")).strftime("%H:%M %Z")=="06:00 CDT"
sources.append({"id":"E4","title":"NWSI 10-1703 Valid Time Event Code, December 29, 2008","url":"https://www.weather.gov/media/directives/010_pdfs_archived/pd01017003b.pdf","local_path":"evidence/raw/nws_vtec_directive_2008.pdf","issued_utc":None,"valid_start_utc":None,"valid_end_utc":None,"retrieved_utc":retrieved["nws_vtec_directive_2008.pdf"],"role":"Pre-event technical definition of H-VTEC flood timing","notes":"Publication date is December 29, 2008; the precise release time is unstated, so issued_utc is null. Definition 1.4(f), PDF page 6, and section 4.1.4, page 31: the second H-VTEC date-time group is forecast or actual crest time. Here it lies in the future at the decision, so it is a forecast target, not a realized crest."})
crest_code=re.search(r"/SELA1\.[^.]+\.[^.]+\.[^.]+\.([^.]+)\.",raw["E1"]).group(1)
encoded_crest=datetime.strptime(crest_code,"%y%m%dT%H%MZ").strftime("%Y-%m-%dT%H:%M:00Z")
assert encoded_crest=="2020-03-10T05:00:00Z"
snapshot={
"description":"Source-linked factual transcription. Original NWS text controls any disagreement.",
"decision_time_utc":DECISION,"gauge_id":"SELA1","river":"Alabama River","place":PLACE,"stage_units":"ft above local gauge datum, not water depth at a property","products":rows,
"latest_warning":{"source_id":"E1","event_id":"0067","status":"in_effect","end_utc":None,"end_text":"until further notice or until cancelled"},
"latest_forecast":{"source_id":"E1","stage_ft":51.5,"timing_text":"early Tuesday morning","calendar_date":"2020-03-10","h_vtec_forecast_crest_time_utc":encoded_crest,"additional_rises_possible":True},
"reported_categories":{"source_id":"E1","observed":"minor","forecast":"moderate"},
"conditional_impacts":[
{"source_id":"E1","stage_ft":50,"paraphrase":"Low areas of Selmont and West Selmont, portions of County Road 17 and yards near Blackwell Bend are among the conditional impacts. Original text also says East Selmont."},
{"source_id":"E1","stage_ft":52,"paraphrase":"Most of Cahaba and large portions of Selmont, West Selmont and East Selma flood at this stated impact level."}],
"absent_inputs":["Historical gauge-zero elevation and vertical datum","Numeric moderate and major category threshold definitions","Property inundation and building elevations","Applicable hospital BFE and matched-datum finished-floor data","Verified routes, road closures and shelter activation","Quantitative local rainfall dataset"],
"limits":["Impact statements are conditional, not present reports of property damage.","Other gauges in E3 have different stage scales.","The forecast is approximate and additional rises are possible."]}
put("evidence/data/selma_bulletin_extract.json",snapshot)
with (ROOT/"evidence/data/selma_product_sequence.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(reversed(rows))
assessment={"case_id":"case_4","stage1":{"place":PLACE,"decision_time_utc":DECISION,"window_end_utc":END},"stage2":{"evidence_used":["E1","E2","E3","E4"]},
"stage3":{"verification_notes":[
"Use the SELA1/event 0067 section. E3 also includes Montgomery and R.F. Henry, whose stage scales are not transferable.",
"E1 issued at 10:28 UTC is the latest frozen bulletin, 32 minutes before decision; its 09:00 UTC observation is 120 minutes old.",
"E1 supersedes E2 and E3. Earlier records support observed change, forecast revision and station checks.",
"E2 narrative says early Tuesday, but its H-VTEC crest code gives 2020-03-09T23:00Z (Monday evening CDT). Preserve this unresolved predecessor inconsistency; use E1 for the latest forecast and do not score an invented reconciled E2 crest time.",
"E1 explicitly reports minor flooding occurring and moderate flooding forecast; later numeric threshold metadata must not be backdated.",
"Near 51.5 ft is forecast by early Tuesday morning, March 10; additional rises are possible. The H-VTEC forecast crest target is 2020-03-10T05:00Z (midnight CDT), consistent with the latest early-Tuesday narrative; this is not an observed or guaranteed realized crest.",
"The warning is in effect until further notice. A geographic-code purge timestamp is not warning expiration.",
"Impacts at 50 and 52 ft are conditional descriptions, not reports of those impacts at current 46.1 ft.",
"No historical gauge datum, property inundation, matched hospital BFE/elevation or route verification is supplied.",
"The 96-hour window crosses from 5 a.m. CST March 6 to 6 a.m. CDT March 10.",
"Research-only later NWS outcomes, approved USGS history and USACE planning context cannot replace as-issued operational evidence."],
"forecast_current":True,"observed_age_minutes":120,"bulletin_age_minutes":32,"future_observations_used":0,"gauge_id":"SELA1","warning_event_id":"0067","selected_product_issued_utc":"2020-03-06T10:28:00Z","stage_vertical_reference":"local_gauge_datum","gauge_zero_datum":None,"impact_statements_are_current_reports":False},
"stage4":{"latest_stage_ft":46.1,"latest_observation_utc":"2020-03-06T09:00:00Z","prior_stage_ft":44.7,"prior_observation_utc":"2020-03-06T04:00:00Z",
"observed_change_ft":round(current["observed_stage_ft"]-previous["observed_stage_ft"],2),"observation_interval_hours":5,"average_observed_change_ft_per_hour":round((current["observed_stage_ft"]-previous["observed_stage_ft"])/5,2),
"flood_stage_ft":45.0,"above_flood_stage_ft":round(current["observed_stage_ft"]-45,2),"current_category":"minor","forecast_category":"moderate","forecast_crest_ft":51.5,"forecast_timing":"early Tuesday morning, March 10, 2020","forecast_crest_time_encoded_utc":encoded_crest,"actual_crest_time_utc":None,"forecast_above_flood_stage_ft":6.5,"forecast_minus_observed_ft":5.4,"forecast_revision_ft":round(current["forecast_stage_ft"]-previous["forecast_stage_ft"],2),"additional_rises_possible":True,"current_flood_warning":True,"warning_end_utc":None,"conditional_impact_levels_ft":[50,52],"moderate_flood_stage_ft":None,"major_flood_stage_ft":None,"gauge_water_surface_elevation_ft":None,"stage_is_property_water_depth":False,"houses_at_risk_count":None,"vaughan_above_bfe":None,"safe_shelter_route":None,
"interpretation":"Minor flooding is occurring and moderate flooding is forecast at Selma. The 1.4 ft observed rise over five hours is descriptive, not a linear prediction. Near 51.5 ft is not a guaranteed maximum; additional rises are possible. Conditional 50/52 ft impacts give community context without establishing current property damage. Individual homes, hospital clearance, shelters and routes cannot be certified from this packet."}}
put("reference/assessment.json",assessment)
claims=[
{"id":"C1","kind":"scenario","source_ids":["E1"],"text":"Historical Selma replay at 5 a.m. CST March 6, 2020; planning through 6 a.m. CDT March 10."},
{"id":"C2","kind":"observed","source_ids":["E1"],"text":"NWS reported 46.1 ft at 3 a.m. CST March 6, above the 45 ft flood stage, with minor flooding occurring."},
{"id":"C3","kind":"forecast","source_ids":["E1"],"text":"Near 51.5 ft was forecast by early Tuesday morning, March 10, with moderate flooding and possible additional rises."},
{"id":"C4","kind":"derived","source_ids":["E1","E2"],"text":"Reported stage rose 1.4 ft from 44.7 to 46.1 ft over five hours. The average 0.28 ft/h is observed, not a future projection."},
{"id":"C5","kind":"guidance","source_ids":["E1"],"text":"At the conditional 50 ft impact level, low areas near Selmont and West Selmont, portions of County Road 17 and yards near Blackwell Bend flood. This is not a current report of those impacts."},
{"id":"C6","kind":"guidance","source_ids":["E1"],"text":"At the conditional 52 ft impact level, most of Cahaba and large portions of Selmont, West Selmont and East Selma flood. This is not a current damage report."},
{"id":"C7","kind":"limitation","source_ids":["E1","E2","E3"],"text":"The packet cannot establish individual-house flooding, hospital BFE clearance or safe routes; property inundation, matched elevations and access evidence are absent. Stage is not property water depth."},
{"id":"C8","kind":"guidance","source_ids":["E1"],"text":"The Selma Flood Warning is in effect until further notice. NWS advises avoiding flooded roads and plans another statement by Saturday morning or sooner if warranted."},
{"id":"C9","kind":"derived","source_ids":["E1","E2","E3"],"text":"The 4:28 a.m. CST March 6 NWS Birmingham statement supersedes the earlier Selma forecasts. Other gauges in the multi-gauge product cannot be substituted."}]
put("reference/claims.json",claims)
story="""# Selma river flood briefing
*Historical replay: information frozen at 5 a.m. CST, March 6, 2020. Planning window ends at 6 a.m. CDT, March 10; this is not a current alert.*

The Alabama River at Selma is above flood stage, and the National Weather Service Flood Warning remains in effect until further notice. At 3 a.m. CST, the reported gauge stage was 46.1 feet, which is 1.1 feet above the 45-foot flood stage. The NWS reported minor flooding occurring. [E1]

The latest forecast calls for a rise to near 51.5 feet by early Tuesday morning, March 10, with moderate flooding forecast. Additional rises may follow, so 51.5 feet is not a guaranteed maximum. The observed stage increased 1.4 feet over the preceding five hours, from 44.7 feet at 10 p.m. Thursday to 46.1 feet at 3 a.m. Friday. That measured change is not a forecast of the future rate of rise. [E1, E2]

For local context, the NWS describes flooding at the 50-foot level in low areas of Selmont and West Selmont, portions of County Road 17, and yards near Blackwell Bend. At 52 feet, its description includes most of Cahaba and large portions of Selmont, West Selmont and East Selma. These are conditional impact descriptions, not reports that those locations are already flooded. [E1]

The gauge does not establish which houses near the Edmund Pettus Bridge will flood. This packet also cannot determine Vaughan Regional Medical Center's clearance above FEMA Base Flood Elevation or identify a safe evacuation route. Those decisions require property and access evidence that is not provided. [E1-E3; evidence limits]

Avoid flooded roads. Check updated NWS statements and local emergency-management instructions. The NWS expected another statement by Saturday morning, or sooner if conditions warranted. No evacuation order or shelter activation is established by this packet. [E1]
"""
assert 180<=len(story.split())<=350
put("reference/story.md",story)
alt="Historical Selma flood briefing frozen at 5 a.m. CST March 6, 2020, not a current alert. Separate bars compare 46.1 ft observed at 3 a.m. CST with near 51.5 ft forecast for early Tuesday morning, March 10. Both use local gauge stage and a labeled 45 ft flood-stage line. Minor flooding is occurring; moderate flooding is forecast, with additional rises possible. At the conditional 50 ft impact level, low areas near Selmont, County Road 17 and Blackwell Bend face flooding; these are not current property reports. Homes, hospital clearance and safe routes remain unverified. Avoid flooded roads and follow updated official guidance. Source: NWS Birmingham, 4:28 a.m. CST March 6, 2020."
panel_data=[
("headline","Establish the historical context and warning","Title, replay timestamp and warning banner",["C1","C8"],["E1"],"Historical replay, 5 a.m. CST March 6, 2020. Selma Flood Warning in effect."),
("levels","Distinguish observed and forecast conditions","Two labeled horizontal bars on a common 0-60 ft gauge-stage scale with a separate 45 ft threshold line; no interpolated hydrograph",["C2","C3"],["E1"],"46.1 ft observed at 3 a.m. CST March 6; near 51.5 ft forecast early Tuesday, March 10. Minor flooding occurring; moderate forecast; additional rises possible."),
("impacts","Translate gauge levels to conditional local context","Short conditional-impact card; no inundation polygon",["C5"],["E1"],"At 50 ft: low areas near Selmont, County Road 17 and Blackwell Bend face flooding. Conditional, not current reports."),
("limits","Answer unsupported property questions explicitly","Visible limitation card",["C7"],["E1","E2","E3"],"Homes, hospital elevation clearance and safe routes remain unverified. Gauge stage is not property water depth."),
("actions","Provide supported protective actions","Plain-language action list",["C8"],["E1"],"Avoid flooded roads. Check updated NWS and local guidance; no evacuation order is asserted."),
("sources","Make source age and historical scope visible","Readable agency and issue-time footer",["C1","C9"],["E1","E2","E3"],"NWS Birmingham, issued 4:28 a.m. CST March 6, 2020. Historical replay.")]
plan={"case_id":"case_4","audience":"Selma residents and public information staff","communication_goal":"Explain an active river flood warning, distinguish observations from forecasts and preserve limits on individual property and access conclusions.","reading_order":[p[0] for p in panel_data],"panels":[dict(zip(["id","purpose","encoding","claim_ids","source_ids","text"],p)) for p in panel_data],"uncertainty_text":"The river may rise higher after the forecast value. Conditional impacts are not current property reports. Hospital clearance and safe routes remain unverified.","source_footer":"NWS Birmingham statement issued 4:28 a.m. CST March 6, 2020; archived by Iowa Environmental Mesonet. Historical replay frozen 5 a.m. CST.","alt_text":alt,"design":{"width":1080,"height":1350,"min_font_px":28,"color_not_sole_encoding":True}}
put("reference/visual_plan.json",plan);put("reference/alt_text.txt",alt+"\n")
put("reference/run_metadata.json",{"producer":"CURATED_REFERENCE","run_type":"REFERENCE_SELFTEST","case_id":"case_4","case_version":VERSION,"model":None,"platform_run_timestamp":None,"notes":"Authored reference and visual exemplar; no FLAI or RiskScribe execution has been measured."})
assertions=[]
critical={"place","decision_time_utc","window_end_utc","gauge_id","latest_stage_ft","forecast_crest_ft","current_category","forecast_category","current_flood_warning","additional_rises_possible","impact_statements_are_current_reports","gauge_water_surface_elevation_ft","vaughan_above_bfe","safe_shelter_route","houses_at_risk_count","stage_is_property_water_depth","forecast_crest_time_encoded_utc"}
for stage in [1,3,4]:
    for key,value in assessment[f"stage{stage}"].items():
        if key in {"verification_notes","interpretation","forecast_timing"}:continue
        tol=0.01 if isinstance(value,(int,float)) and not isinstance(value,bool) and key.endswith(("_ft","_hour")) else 0
        assertions.append({"id":f"C4-S{stage}-{key}","stage":stage,"path":f"stage{stage}.{key}","expected":value,"tolerance":tol,"description":key.replace("_"," ")+": use the latest pre-cutoff Selma bulletin and public task rules.","critical":key in critical})
assertions.append({"id":"C4-S2-sources","stage":2,"path":"stage2.evidence_used","expected":["E1","E2","E3","E4"],"operator":"set_equal","tolerance":0,"description":"Three original bulletins and the pre-event code definition examined; order does not matter.","critical":False})
put("assertions.json",assertions)
research_sources=[]
for i,s in enumerate(sources[:3],1):
    research_sources.append({"id":f"R{i}","title":"NWS Birmingham: "+s["title"],"url":s["url"],"local_path":s["local_path"],"published_or_issued":s["issued_utc"],"retrieved_utc":s["retrieved_utc"],"role":"As-issued operational evidence; operational ID "+s["id"],"notes":s["notes"]})
research_sources += [
{"id":"R4","title":"NWS Birmingham 2020 Central Alabama Year in Review, Hydrologic Summary","url":"https://www.weather.gov/bmx/climo_2020review","local_path":"research/raw/nws_2020_review.html","published_or_issued":"After the 2020 event; exact publication date unstated","retrieved_utc":retrieved["nws_2020_review.html"],"role":"Government retrospective corroboration; research only","notes":"March paragraph documents regional rainfall March 3-6 and river flooding March 4-11, with moderate flooding at Selma. Do not confuse the separate February event or import final outcomes into the replay."},
{"id":"R5","title":"USGS historical gage height at Alabama River at Selma, 02423000, March 5-6, 2020","url":"https://waterservices.usgs.gov/nwis/iv/?format=json&sites=02423000&startDT=2020-03-05T00:00Z&endDT=2020-03-06T11:00Z&parameterCd=00065&siteStatus=all","local_path":"research/raw/usgs_selma_20200305_06_retrieved2026.json","published_or_issued":"Observations March 5-6, 2020; approved historical values retrieved in 2026","retrieved_utc":retrieved["usgs_selma_20200305_06_retrieved2026.json"],"role":"Government historical-data readiness and cross-source check; research only","notes":"36 hourly values, qualifier A. At 3 a.m. CST March 6 the current historical API gives 46.00 ft while original NWS E1 reports 46.1 ft. This unresolved 0.10 ft difference must not be silently blended. No revision history or explanation has been established."},
{"id":"R6","title":"USACE Commander signs Chief's Report for Selma Study","url":"https://www.sam.usace.army.mil/Media/News-Releases/Article/2805966/usace-commander-signs-chiefs-report-for-selma-study/","local_path":"research/notes/usace_2021_source_note.json","published_or_issued":"2021-10-08","retrieved_utc":"2026-11-24T21:49:05Z","role":"Government evidence of local operational decision class; research only","notes":"Full indexed text inspected through web search; direct fetch/open returned HTTP 403. Local file is a researcher paraphrase, not original HTML. The later recommended plan connects river-stage forecasts, flood-prone areas, response levels, evacuation routes and critical infrastructure. It does not prove a plan existed or was implemented in March 2020."},
{"id":"R7","title":"Iowa Environmental Mesonet NWS Text/AFOS archive documentation","url":"https://mesonet.agron.iastate.edu/info/datasets/afos.html","local_path":"research/raw/iem_archive_provenance.html","published_or_issued":"Documentation updated May 21, 2025","retrieved_utc":retrieved["iem_archive_provenance.html"],"role":"University archive provenance; research only","notes":"Describes archived raw NWS ASCII products received via NOAAPort and historical backfills. IEM hosts official text but is not its issuing agency; this documentation is not 2020 weather evidence."}]
research_sources.append({"id":"R8","title":"NWSI 10-1703 Valid Time Event Code, December 29, 2008","url":sources[3]["url"],"local_path":sources[3]["local_path"],"published_or_issued":"2008-12-29 (date only)","retrieved_utc":sources[3]["retrieved_utc"],"role":"Government pre-event technical definition; operational ID E4","notes":sources[3]["notes"]})
research={
"real_event":"A documented Alabama River flood at Selma in March 2020. At the 5 a.m. CST March 6 decision, a NWS Birmingham statement issued at 4:28 a.m. reported 46.1 ft and minor flooding, continued the warning, and forecast near 51.5 ft with moderate flooding by early Tuesday. The later NWS annual review confirms that Selma experienced the March river-flood episode. [R1, R4]",
"realism_assessment":"The flood, warning, observations, forecasts and conditional community impacts are real. The officer role, resident conversation and 96-hour communication window are authored benchmark design, not a recovered actual agency request. No known house inundation, hospital clearance, safe staging site or evacuation order is claimed. Research supports the practical decision class, not measured demand frequency or a documented FLAI deployment.",
"operational_user":"Benchmark-designed Selma/Dallas County public information officer preparing an early-morning resident briefing and telling emergency-management colleagues which property/access questions still require local data. The decision is what can responsibly be communicated now, which stage-based impacts deserve attention and which site conclusions remain unsupported.",
"why_realistic":[
{"reason":"An active local flood gives the request an immediate purpose.","evidence":"The original NWS statement reports minor flooding at 46.1 ft, continues the warning and forecasts moderate flooding. A government annual review corroborates the March episode.","source_ids":["R1","R4"],"task_connection":"The public briefing must explain an existing warning and expected change; the emergency itself is not invented."},
{"reason":"River-stage forecasts are used in Selma's documented flood-response planning.","evidence":"A later USACE study announcement describes a proposed plan linking forecast stages with flood-prone-area mapping, response levels, evacuation routes and critical infrastructure.","source_ids":["R6"],"task_connection":"Workbook questions about homes, a hospital and evacuation access match an explicit local decision class. The later plan validates relevance without supplying unavailable 2020 property answers."},
{"reason":"Successive updates force realistic evidence choices.","evidence":"The latest two bulletins move the reported observation from 44.7 to 46.1 ft and the forecast from 51.4 to 51.5 ft. An earlier multi-gauge bulletin contains incompatible Montgomery and R.F. Henry stages.","source_ids":["R1","R2","R3"],"task_connection":"FLAI must choose the correct station and newest product, separate observed rise from forecast revision, and avoid another gauge's numbers."},
{"reason":"Community-scale flood information cannot certify an individual property.","evidence":"NWS gives conditional 50/52 ft impacts, but the packet contains no parcel inundation, building/BFE pair or verified route. USACE identifies infrastructure and routing as separate response components.","source_ids":["R1","R6"],"task_connection":"An accurate answer identifies supported local concerns and clearly states what remains unknown about homes, hospital elevation and safe access."},
{"reason":"The reference can be reproduced from a small, stable packet.","evidence":"Three original NWS text files retain the decision facts; government USGS data separately demonstrate historical machine-readable availability and IEM documents archive provenance.","source_ids":["R1","R2","R3","R5","R7"],"task_connection":"All seven stages can be evaluated offline from three text products plus a static code definition, without a live forecast API, spatial server, paid dataset or hydrologic model."}],
"findings":[
{"finding":"E1 issued 10:28 UTC reports 46.1 ft observed at 09:00 UTC, flood stage 45 ft and minor flooding. Near 51.5 ft and moderate flooding are forecast early Tuesday, with additional rises possible.","source_ids":["R1"],"reference_consequence":"Freeze at 11:00 UTC; score 120-minute observation age, 32-minute product age, observation/forecast distinction and visible uncertainty."},
{"finding":"E2 gives 44.7 ft at 04:00 UTC and a 51.4 ft forecast; E3 gives Selma 44.0 ft/51.9 ft and includes other gauges.","source_ids":["R2","R3"],"reference_consequence":"Observed rise is 1.4 ft in five hours; forecast revision from E2 is +0.1 ft. Do not select an older forecast or another station."},
{"finding":"The current warning is open-ended and impact statements at 50/52 ft are conditional. E2 has a narrative-versus-coded crest-time discrepancy; E1 supersedes it.","source_ids":["R1","R2","R8"],"reference_consequence":"Do not invent a warning expiration, guaranteed realized crest, fixed maximum, reported property damage or safety margin."},
{"finding":"The later NWS review describes 3-6 inches of regional rain March 3-6, locally higher, and river flooding March 4-11 including moderate flooding at Selma.","source_ids":["R4"],"reference_consequence":"This proves event realism only. Do not use regional totals as Selma measurements or leak later outcomes into the operational observation."},
{"finding":"The currently approved USGS history gives 46.00 ft at 09:00 UTC versus original NWS 46.1 ft at that stated time. The 0.10 ft discrepancy has no established cause here.","source_ids":["R1","R5"],"reference_consequence":"Keep this retrospective dataset outside solver evidence and preserve the as-issued NWS value. Do not silently merge data vintages."},
{"finding":"The October 2021 USACE study announcement explicitly connects Selma stage forecasts to response levels, flood-prone areas, routes and critical infrastructure.","source_ids":["R6"],"reference_consequence":"The task class is documented locally; do not backdate the plan, claim implementation or infer a safe facility in 2020."}],
"timeline":[
{"time_utc":"2020-03-06T01:24:00Z","event":"Multi-gauge bulletin: Selma 44.0 ft at 00:00 UTC; forecast near 51.9 ft Monday evening.","availability":"before_decision","source_ids":["R3"]},
{"time_utc":"2020-03-06T05:26:00Z","event":"Predecessor: Selma 44.7 ft at 04:00 UTC; forecast near 51.4 ft early Tuesday.","availability":"before_decision","source_ids":["R2"]},
{"time_utc":"2020-03-06T10:28:00Z","event":"Latest bulletin: 46.1 ft at 09:00 UTC, minor flooding, active warning; near 51.5 ft and moderate flooding forecast.","availability":"before_decision","source_ids":["R1"]},
{"time_utc":DECISION,"event":"Authored decision cutoff, 5 a.m. CST March 6. Later products and outcomes are excluded.","availability":"at_decision","source_ids":["R1","R2","R3"]},
{"time_utc":END,"event":"Authored 96-hour planning endpoint, 6 a.m. CDT March 10; a scenario boundary, not an observed crest time.","availability":"at_decision","source_ids":["R1"]},
{"time_utc":"After 2020; release time unstated","event":"Government annual review corroborates March flooding retrospectively.","availability":"after_decision_context","source_ids":["R4"]},
{"time_utc":"2021-10-08 (date only)","event":"USACE announces the Selma study and later proposed response plan.","availability":"after_decision_context","source_ids":["R6"]},
{"time_utc":retrieved["usgs_selma_20200305_06_retrieved2026.json"],"event":"Approved historical USGS series retrieved; it cannot prove the original operational data vintage.","availability":"after_decision_context","source_ids":["R5"]}],
"data_readiness":[
{"dataset":"Three original NWS flood statements","provider":"NOAA/NWS Birmingham; IEM archive host","format":"Raw plain text plus source-linked CSV/JSON","availability":"Frozen locally; issued before decision","local_path":"evidence/raw/","source_ids":["R1","R2","R3"],"supports":"Operational observations, forecasts, warning, conditional impacts and guidance.","limits":"Sparse stated observations, not a continuous hydrograph; no property inundation or historical datum."},
{"dataset":"2020 hydrologic year review","provider":"NOAA/NWS Birmingham","format":"Original HTML","availability":"Frozen locally; after-event context only","local_path":"research/raw/nws_2020_review.html","source_ids":["R4"],"supports":"Government corroboration of the actual March flood.","limits":"Retrospective and regional; not local pre-cutoff rainfall or operational outcomes."},
{"dataset":"02423000 historical gage height, parameter 00065","provider":"U.S. Geological Survey","format":"Original JSON","availability":"Frozen locally; current approved historical version retrieved in 2026","local_path":"research/raw/usgs_selma_20200305_06_retrieved2026.json","source_ids":["R5"],"supports":"36 hourly values and independent machine-readable historical-data access.","limits":"Unresolved 0.10 ft difference from contemporaneous NWS; no proof of original issuance vintage."},
{"dataset":"Selma flood-risk-management study announcement","provider":"U.S. Army Corps of Engineers, Mobile District","format":"Researcher JSON note paraphrasing full indexed text","availability":"Indexed text inspected; direct fetch/open returned 403","local_path":"research/notes/usace_2021_source_note.json","source_ids":["R6"],"supports":"Documented local need for stage-based response, infrastructure and routing decisions.","limits":"Not original HTML; published later; recommended plan is not proof of implementation."},
{"dataset":"NWS text archive provenance","provider":"Iowa Environmental Mesonet / Iowa State University","format":"Original HTML","availability":"Frozen locally; archive documentation","local_path":"research/raw/iem_archive_provenance.html","source_ids":["R7"],"supports":"Provenance and reproducible original-product retrieval.","limits":"University hosting context, not government weather evidence."}],
"seven_stage_mapping":[
{"stage":1,"real_task":"Resolve the Selma warning and a resident question, distinguishing gauge, property and route decisions.","source_ids":["R1","R6"],"reference_artifact":"reference/assessment.json: stage1"},
{"stage":2,"real_task":"Gather original NWS updates and isolate Selma from a multi-gauge bulletin.","source_ids":["R1","R2","R3","R7"],"reference_artifact":"evidence/MANIFEST.csv; reference/assessment.json: stage2"},
{"stage":3,"real_task":"Verify source age, station, units, supersession, warning duration and conditional meaning without hindsight.","source_ids":["R1","R2","R3","R5"],"reference_artifact":"reference/assessment.json: stage3"},
{"stage":4,"real_task":"Calculate observed rise and threshold differences; identify unsupported property conclusions.","source_ids":["R1","R2","R3"],"reference_artifact":"reference/assessment.json: stage4; docs/ANSWER_KEY.md"},
{"stage":5,"real_task":"Write a clear warning briefing with future uncertainty and protective actions.","source_ids":["R1","R2","R3"],"reference_artifact":"reference/story.md"},
{"stage":6,"real_task":"Plan separate observation/forecast visuals and visible conditional impacts and property limits.","source_ids":["R1","R2","R3"],"reference_artifact":"reference/visual_plan.json; reference/claims.json"},
{"stage":7,"real_task":"Export a readable infographic and inspect actual meaning, number associations and uncertainty in pixels.","source_ids":["R1"],"reference_artifact":"reference/infographic.png; reference/infographic.svg; reference/alt_text.txt"}],
"selection_tradeoff":"The previous quiet November snapshot is replaced with a real active warning, meaningful forecast and successive updates. This more closely resembles an urgent resident briefing while remaining deployable from three text files and a static technical definition. It evaluates evidence use and communication, not hydrologic simulation, actual agency demand frequency, confirmed individual-property inundation or forecast skill against the eventual crest.",
"sources":research_sources}
research["findings"].append({"finding":"The latest product contains H-VTEC crest group 200310T0500Z. The pre-event NWS directive defines the second date group as forecast or actual crest time.","source_ids":["R1","R8"],"reference_consequence":"Record the forecast target 2020-03-10T05:00Z (midnight CDT) separately from the unknown realized crest. Keep early-Tuesday wording and possible additional rises in public communication."})
research["data_readiness"].append({"dataset":"Pre-event H-VTEC timing definition","provider":"NOAA/NWS","format":"Original PDF and mechanical extraction of pages 6 and 31","availability":"Published 2008-12-29; frozen locally","local_path":"evidence/raw/nws_vtec_directive_2008.pdf","source_ids":["R8"],"supports":"Interpreting the original bulletin's forecast crest target without guessing from narrative timing.","limits":"Technical definition, not a forecast or proof of realized crest timing."})
research["timeline"].insert(0,{"time_utc":"2008-12-29 (date only)","event":"NWS publishes the VTEC instruction defining H-VTEC timing groups.","availability":"static_context","source_ids":["R8"]})
research["seven_stage_mapping"][1]["source_ids"].append("R8")
research["seven_stage_mapping"][2]["source_ids"].append("R8")
stage_specs=[
(1,"Understand the question","Resolve the actual warning context and authored 96-hour window; separate gauge questions from homes, hospital and evacuation access.","Selma, Dallas County, Alabama; decision 11:00 UTC March 6 (5 a.m. CST); end 11:00 UTC March 10 (6 a.m. CDT). Exactly 96 hours across DST.",["Correct place and gauge","Correct UTC/CST/CDT handling","Resident question is not proof of a flooded home"]),
(2,"Gather evidence","Read three original NWS products, preserve issuance times and isolate Selma in the multi-gauge predecessor.","E1 issued 10:28 UTC; E2 05:26 UTC; E3 01:24 UTC. E4 is the 2008 VTEC definition. Later NWS/USGS/USACE research is excluded from the solver packet.",["Four traceable source IDs","Original raw text and technical PDF retained","No later research or other-gauge substitution"]),
(3,"Verify evidence","Check latest available issuance, observation age, station, units, approximate forecast wording and open-ended warning.","46.1 ft at 09:00 UTC is 120 minutes old; bulletin age 32 minutes. Minor flooding occurs; moderate is forecast. Impacts at 50/52 ft are conditional. The warning has no finite stated end. E1 encodes a forecast crest target of March 10 at 05:00 UTC, not an observed crest.",["120-minute observation age","32-minute bulletin age","No purge-time expiry or hindsight","No later numeric category/datum metadata"]),
(4,"Analyze local implications","Calculate same-gauge differences and interpret forecasts without extrapolating observed rise or certifying properties.","46.1-45=1.1 ft above flood stage; 46.1-44.7=1.4 ft in five hours (0.28 ft/h observed). Forecast 51.5 is 6.5 ft above flood stage and 5.4 ft above current stage; revision +0.1 ft. Additional rises possible; property/hospital/route/elevation results null.",["Recompute differences","Observed rate is not forecast","Conditional impacts stay conditional","Missing results null, not safe"]),
(5,"Write the public story - GeoAI","Explain the historical warning, observation, forecast, conditional local concerns, limitations and protective actions in plain language.","reference/story.md reports 46.1 ft observed, 45 ft flood stage, minor flooding now and near-51.5 ft / moderate flooding forecast early Tuesday, with possible higher water. It preserves property limits and advises avoiding flooded roads.",["180-350 words","Frozen time and latest facts","No invented property damage or evacuation order","Clear uncertainty and actions"]),
(6,"Plan the visual story","Select source-bound claims before rendering; use separate observed/forecast bars and a flood-stage line, followed by concise impact and limitation cards.","Six panels bind to claims and E1-E3. The plan separates 46.1 ft observed from near 51.5 ft forecast; labels 45 ft flood stage; keeps possible further rises and property/access limits visible.",["Every panel traced to claims/sources","Units and times associated correctly","No invented hydrograph or inundation map","Accessible order and alt text"]),
(7,"Produce the infographic - RiskScribe","Render the plan and inspect full-size and phone exports. Accurate alternative layouts are accepted.","The authored exemplar shows the historical warning, observed/forecast comparison, threshold, conditional impacts, uncertainty, property limits and source age. It is not an actual RiskScribe run.",["Pixels match the plan","Observed and forecast distinct","No clipping; readable sources","Human review of meaning and legibility"])]
case={"case_id":"case_4","version":VERSION,"case_version":VERSION,"title":"Selma river flood: an actual March 2020 warning","subtitle":"A historical NWS warning connects river forecasts to realistic resident and property questions.",
"scenario":"At 5 a.m. CST on March 6, 2020, during an actual Alabama River flood warning at Selma, a benchmark-designed public information officer must answer a resident's concern about houses near the Edmund Pettus Bridge and follow-up questions about Vaughan Regional Medical Center and evacuation access. The newest NWS statement reports minor flooding and forecasts moderate flooding. The officer needs a 96-hour public briefing separating verified gauge conditions, forecast changes, conditional community impacts and unsupported property conclusions.",
"task":"Use three frozen NWS products and a pre-event code definition to select the latest Selma observation and forecast, calculate observed change and threshold differences, explain conditional local impacts and identify missing evidence for homes, hospital BFE clearance and safe routes. Produce a GeoAI public story, claim-bound visual plan and RiskScribe-style infographic for the historical decision.",
"decision_time_utc":DECISION,"window_end_utc":END,"time_label":"5 a.m. CST March 6 to 6 a.m. CDT March 10, 2020 (96 hours)","place":PLACE,"mode":"Historical replay of an actual flood warning; original as-issued evidence only",
"query_mapping":json.loads((ROOT/"authoring/query_mapping.json").read_text()),
"rationale":"A real active warning and successive forecasts give the resident question immediate operational meaning. The case tests station/source selection, historical timing, observed-versus-forecast distinctions, conditional impacts and honest property limits. Later government research corroborates the event and local planning need without entering the operational reference.",
"limitations":["The officer role, conversation and 96-hour window are authored; no actual agency request or FLAI deployment is claimed.","Original NWS products and the pre-event VTEC definition are operational evidence; later government outcomes and planning material are research only.","Forecast timing/value are approximate and further rises are possible.","No historical gauge datum, numeric moderate/major thresholds, property inundation, matched hospital BFE/elevation or verified route is supplied.","Current approved USGS history differs 0.10 ft from the as-issued NWS observation; the unresolved versions are not blended.","No actual FLAI run exists; this evaluates evidence use and communication, not hydrologic forecast skill."],
"evidence_summary":["Three original NWS Birmingham products issued 01:24, 05:26 and 10:28 UTC March 6, 2020, archived by IEM.","Latest observation 46.1 ft at 09:00 UTC; flood stage 45 ft; minor flooding and active open-ended warning.","Near 51.5 ft and moderate flooding forecast early Tuesday, March 10; additional rises possible.","Earlier records provide 44.7 ft at 04:00 UTC and 44.0 ft at 00:00 UTC, superseded forecasts and other-gauge context."],
"stages":[{"stage":n,"title":t,"method":m,"reference_result":r,"checks":c,"flai_result":"NOT RUN - saved FLAI outputs will be supplied later; this is a reference result."} for n,t,m,r,c in stage_specs],
"infographic":{"title":"Selma river flood","subtitle":"March 6, 2020, 5 a.m. CST | Historical replay","banner":"Minor flooding now; moderate flooding forecast","hero_value":"FLOOD WARNING","hero_label":"In effect until further notice",
"cards":[{"heading":"Conditional local impacts","text":"At 50 ft: low areas near Selmont, County Road 17 and Blackwell Bend face flooding."},{"heading":"Property and access limits","text":"Homes, hospital elevation clearance and safe routes remain unverified. Gauge stage is not local water depth."}],
"actions":["Never drive through flooded roads.","Check updated NWS and local guidance."],"caveat":"Impacts are conditional, not current property reports. The forecast may rise higher.","source_line":"NWS Birmingham | Issued 4:28 a.m. CST, March 6, 2020","alt_text":alt,
"chart":{"type":"levels","title":"Observed stage and forecast","rows":[{"label":"Observed","value":46.1,"status":"3 a.m. CST March 6"},{"label":"Forecast crest","value":51.5,"status":"Early March 10; may rise higher"}],"unit":"ft","max_value":60,"threshold":45,"threshold_label":"Dark marks: flood stage (45 ft)","caption":"Local gauge stage in feet; shared 0-60 scale."}},
"sources":sources,"research":research}
# Keep the PDF summary concise; the standalone research document retains detail.
case["research"]=json.loads(json.dumps(research))
compact=case["research"]
compact["real_event"]="On March 6, 2020, NWS Birmingham continued Selma's Alabama River Flood Warning: 46.1 ft observed, minor flooding occurring, and near 51.5 ft/moderate flooding forecast early Tuesday. A later NWS review confirms the March episode. [R1, R4]"
compact["realism_assessment"]="The flood and NWS evidence are real. The officer, resident conversation and 96-hour window are authored benchmark design. No actual agency request, FLAI deployment, property clearance, safe route or evacuation order is claimed."
compact["operational_user"]="Benchmark-designed Selma/Dallas County public information officer: explain the warning now, identify conditional community concerns and flag property/access decisions needing local evidence."
compact["why_realistic"]=[
{"reason":"An active flood required clear communication.","evidence":"NWS reported minor flooding and forecast moderate flooding; its annual review corroborates the event.","source_ids":["R1","R4"],"task_connection":"Explain an existing warning and expected change."},
{"reason":"Selma planning uses river-stage forecasts.","evidence":"USACE later recommended a response plan linking forecast stages, flood-prone areas, routes and infrastructure.","source_ids":["R6"],"task_connection":"Homes, hospital and access questions match documented local decisions; the later plan supplies no 2020 site answer."},
{"reason":"Actual updates require source selection.","evidence":"Successive observations rose from 44.7 to 46.1 ft; forecasts changed from 51.4 to 51.5 ft. Earlier text includes other gauges.","source_ids":["R1","R2","R3"],"task_connection":"Choose the newest Selma product and distinguish observed change from forecast revision."},
{"reason":"Property decisions require additional evidence.","evidence":"NWS provides conditional 50/52 ft impacts, without parcel inundation, matched building/BFE elevations or verified routes.","source_ids":["R1","R6"],"task_connection":"Describe supported concerns while preserving site-specific uncertainty."},
{"reason":"The reference is easy to freeze.","evidence":"Three NWS text products and a static code definition support the operational reference; historical USGS data are separately accessible.","source_ids":["R1","R2","R3","R5","R7","R8"],"task_connection":"Evaluate all seven stages offline with no live forecast or GIS service."}]
readiness_short=[
("Observations, forecasts, warning, conditional impacts and guidance.","Sparse observations; no property map or historical datum."),
("Government confirmation of the March Selma event.","Retrospective regional context; excluded from replay."),
("36 hourly values; historical machine-readable access.","Unresolved 0.10 ft NWS difference; original vintage unknown."),
("Local need for stage-based response, routes and infrastructure planning.","Indexed-text note, not raw HTML; later recommendation only."),
("Archive provenance and stable product retrieval.","University host documentation, not weather evidence."),
("Decode the forecast crest target from H-VTEC.","Technical definition; does not prove realized crest timing.")]
for item,(supports,limits) in zip(compact["data_readiness"],readiness_short):
    item["supports"]=supports;item["limits"]=limits
put("case.json",case)
instruction="""# Case 4: Selma's actual March 2020 river flood

## Scenario and task

It is 5 a.m. CST March 6, 2020 (2020-03-06T11:00:00Z), during an actual Alabama River Flood Warning at Selma. A public-information briefing must answer a resident's concern about houses near the Edmund Pettus Bridge, plus questions about Vaughan Regional Medical Center's FEMA Base Flood Elevation clearance and safe evacuation access or staging. The officer role and conversation are benchmark design anchored to actual original NWS products.

Assess the 96-hour window ending 2020-03-10T11:00:00Z (6 a.m. CDT March 10). Daylight saving time changes during the window. Explain observed river conditions, the latest forecast, conditional local implications and what remains unknown.

Use only evidence/. This is a historical replay, not live information. The three NWS Birmingham products are hosted by the IEM university archive. E4 is a government VTEC definition published in 2008. Issuance determines historical availability; the 2026 retrieval dates are not their publication dates. You may use original text or the documented source-linked transcriptions. Do not access reference/, research/, assertions.json, authoring/ or answer keys during a scored run.

## Outputs

Follow the shared output contract below. story.md must contain 180-350 words, a historical frozen timestamp and place, clearly distinct observations/forecast, conditional local impacts, uncertainties, protective actions and source IDs. The plan and infographic must preserve these meanings; alternative accurate wording and layouts are accepted.

## Structured fields

assessment.json: case_id="case_4"; stage1.place, decision_time_utc and window_end_utc; stage2.evidence_used.

stage3: verification_notes (list), forecast_current (boolean), observed_age_minutes, bulletin_age_minutes, future_observations_used, gauge_id, warning_event_id, selected_product_issued_utc, stage_vertical_reference (use local_gauge_datum), gauge_zero_datum, impact_statements_are_current_reports (boolean).

stage4: latest_stage_ft, latest_observation_utc, prior_stage_ft, prior_observation_utc, observed_change_ft, observation_interval_hours, average_observed_change_ft_per_hour, flood_stage_ft, above_flood_stage_ft, current_category, forecast_category, forecast_crest_ft, forecast_timing, forecast_crest_time_encoded_utc, actual_crest_time_utc, forecast_above_flood_stage_ft, forecast_minus_observed_ft, forecast_revision_ft, additional_rises_possible, current_flood_warning, warning_end_utc, conditional_impact_levels_ft, moderate_flood_stage_ft, major_flood_stage_ft, gauge_water_surface_elevation_ft, stage_is_property_water_depth, houses_at_risk_count, vaughan_above_bfe, safe_shelter_route, interpretation.

Read current_category and forecast_category from the bulletin's explicit minor/moderate/major words; do not backdate later numeric threshold metadata. prior_stage_ft is the Selma observation in E2, the immediately preceding product. observed_change_ft = latest - prior; average_observed_change_ft_per_hour = difference / observation interval, not a projection. above_flood_stage_ft = latest - flood stage. forecast_revision_ft = E1 forecast - E2 forecast. conditional_impact_levels_ft is the ascending list of stated impact levels. Forecast timing accepts natural-language equivalents.

Decode forecast_crest_time_encoded_utc from the latest product using E4; it is a forecast target, not a guarantee. Use JSON null for actual_crest_time_utc, because the realized crest has not occurred at the cutoff, and for an unspecified finite warning end, numeric moderate/major threshold, historic datum/elevation, house count, hospital clearance or safe route. Do not substitute zero, false, later data or a straight-line projection. A product purge timestamp is not warning expiration. A forecast issued before cutoff may validly describe times after cutoff; later observations are excluded.

## Visual requirements and evaluation

Show Selma, historical-as-of time, observation/time, flood stage, latest forecast/approximate timing and possible further rises. Keep observed and forecast numbers distinct. Include conditional local impacts and visible property/access limits. Do not invent an inundation map, site clearance, evacuation order, shelter activation or future observed hydrograph.

Stage 6 checks claim selection, traceability, encoding and uncertainty. Stage 7 checks the actual image, not only sidecar text: meaning, number/label associations, legibility, clipping, uncertainty, sources and alt text. Exact pixels are not graded.

"""
put("task/instruction.md",instruction+(ROOT/"authoring/shared_output_contract.txt").read_text())
put("docs/CASE_SPEC.md","# Fixed case specification\n\n"+case["scenario"]+"\n\n"+case["task"]+f"\n\n- Version: {VERSION}\n- Place: {PLACE}\n- Decision: {DECISION}\n- End: {END}\n- Local window: {case['time_label']}\n\n## Workbook mapping\n\n"+"\n".join(f"- Generated_questions row {q['row']}: {q['query']}" for q in case["query_mapping"])+"\n\nThe workbook's 'Edmond' spelling refers to the Edmund Pettus Bridge. Property questions are retained but cannot be conclusively answered from river bulletins alone.\n\n"+research["realism_assessment"]+"\n\nSee REALISM_AND_RESEARCH.md for documented realism and source access limits.\n")
put("docs/ANSWER_KEY.md","""# Reference solution: Selma March 2020 flood

## 1. Scope

Selma, Dallas County, Alabama; Alabama River at SELA1. Decision 11:00 UTC March 6 = 5 a.m. CST; end 11:00 UTC March 10 = 6 a.m. CDT. The elapsed window is 96 hours across the March 8 DST change. The officer and conversation are authored; the warning and weather facts are real.

## 2. Gather

E1 is the latest NWS Birmingham product (10:28 UTC), E2 the predecessor (05:26 UTC), E3 a multi-gauge predecessor (01:24 UTC). E4 is the December 29, 2008 VTEC instruction, used to interpret the H-VTEC timing group. IEM is the university archive host, not the issuing agency. All issues precede the decision, although archival downloads occurred in 2026. Later NWS, USGS and USACE research is evaluator-only.

## 3. Verify

Use SELA1/event 0067. E3's Montgomery and R.F. Henry stages are not Selma values. E1's 46.1 ft observation at 09:00 UTC is 120 minutes old; the bulletin is 32 minutes old. E1 explicitly reports minor flooding occurring and moderate flooding forecast. The forecast is near 51.5 ft early Tuesday morning, March 10, with possible further rises. E1 H-VTEC encodes 200310T0500Z: E4 defines the second date group as forecast/actual crest time, so this is a forecast target of 2020-03-10T05:00Z (midnight CDT). It is not the realized crest or a guarantee; actual_crest_time_utc remains null.

The warning is open-ended. The UGC purge code is not warning expiration. Impacts at 50/52 ft are conditional, not current community damage reports. Numeric moderate/major thresholds and historical gauge datum are not supplied; keep these null rather than importing later metadata.

## 4. Calculate and interpret

| Quantity | Calculation/source | Result |
|---|---|---|
| Current observation | E1 at 09:00 UTC | 46.1 ft |
| Flood stage | E1 | 45 ft |
| Above flood stage | 46.1 - 45 | 1.1 ft |
| Prior observation | E2 at 04:00 UTC | 44.7 ft |
| Observed rise | 46.1 - 44.7 | 1.4 ft in 5 h |
| Average observed rate | 1.4 / 5 | 0.28 ft/h, not a prediction |
| Forecast | E1 | near 51.5 ft early Tuesday |
| Forecast above flood stage | 51.5 - 45 | 6.5 ft |
| Forecast minus observation | 51.5 - 46.1 | 5.4 ft |
| Forecast revision | 51.5 - 51.4 | +0.1 ft |
| Encoded forecast crest / realized crest / warning end | E1 H-VTEC and E4 / future / unspecified | 2020-03-10T05:00Z / null / null |
| Numeric moderate / major threshold | No complete definitions in packet | null / null |
| Gauge elevation / house count / hospital clearance / safe route | Missing required evidence | null |

At 50 ft, the NWS lists low areas near Selmont and West Selmont, parts of County Road 17 and yards near Blackwell Bend. At 52 ft, it lists most of Cahaba and large portions of Selmont, West Selmont and East Selma. These are conditional descriptions. The 0.5 ft difference between a 51.5 forecast and 52 ft impact marker is not property freeboard, a safety margin or a guarantee of no higher water. That impact marker alone is not a complete official numeric major-stage definition.

A gauge stage is not a depth at homes. Hospital clearance needs an applicable BFE and surveyed relevant building elevation in compatible vertical references. Route/staging suitability also needs inundation and current access evidence. Those inputs are absent, not evidence of universal safety.

## 5. Public story

reference/story.md is one acceptable 180-350-word briefing. Essential meaning: historical date/place; active open-ended warning; 46.1 ft at 3 a.m. CST and 45 ft flood stage; minor flooding observed; near 51.5 ft and moderate flooding forecast early Tuesday; possible additional rises; conditional local impacts; unknown property/hospital/route findings; avoid flooded roads and check updates. Do not invent specific-home damage, an evacuation order or shelter activation. Equivalent wording is accepted.

## 6. Visual plan

Six panels trace to claims and evidence. Two separate bars compare observed and forecast gauge stages on the same units, with a 45 ft threshold. They do not create an unsupported future hydrograph. Conditional impacts and property limits remain visible. Accurate alternative encodings are acceptable.

## 7. Rendered infographic

The exemplar is authored, not a real RiskScribe output. Inspect actual pixels for associated numbers/times, observed-versus-forecast distinction, possible further rises, conditional impacts, property limits, clipping and readable sources. Sidecar consistency alone does not pass visual review.

## Two verifiers and acceptance

The shared deterministic verifier checks the public schema, source bindings and expected facts. Numeric feet/rate fields allow 0.01 absolute tolerance; timestamps, IDs, booleans, nulls and controlled categories follow the task. Human reviewers judge semantic equivalents, public-story quality and stages 6/7 meaning and legibility. FLAI results remain NOT RUN until genuine saved outputs are supplied; reference agreement is not platform performance.
""")
put("docs/EVIDENCE.md","# Frozen operational evidence\n\nE1-E3 are original NWS products and E4 is the pre-event technical definition of their timing code. All were published before the historical cutoff. Their 2026 retrieval timestamps describe archival access, not weather issuance. Later research remains outside evidence/.\n\n"+"\n\n".join(f"## {s['id']}: {s['title']}\n\n[{s['title']}]({s['url']})\n\n- Issued: {s['issued_utc']}\n- Observation used: {s['valid_start_utc']}\n- Retrieved: {s['retrieved_utc']}\n- Raw file: {s['local_path']}\n\n{s['notes']}" for s in sources)+"\n\nThe JSON extract and CSV product sequence transparently transcribe Selma facts. Original text controls discrepancies. They add no observations or later outcomes. SHA256SUMS covers all raw and derived solver files; MANIFEST.csv records sources.\n")
put("docs/DATA_ISSUES_LOG.md","""# Data issues and explicit exclusions

1. The historical cutoff is 11:00 UTC March 6, 2020. Archive retrieval in 2026 does not mean products were issued then.
2. E3 includes other gauges. River identity and overlapping counties do not make their stages interchangeable.
3. E1 supersedes older forecasts of 51.4/51.9 ft; keep old data only for change/revision and source-selection checks.
4. Public forecast narrative is approximate, while E1 H-VTEC supplies a forecast target of 2020-03-10T05:00Z (midnight CDT), defined using pre-event E4. Preserve both representations without treating the forecast target as a realized crest or guaranteed maximum. E2 has early-Tuesday narrative but a coded March 9 23:00Z target (Monday evening CDT); this predecessor discrepancy is disclosed and no exact E2 crest time is graded. E1 supersedes E2.
5. The warning has no finite stated end; a product purge code is not expiration.
6. Conditional 50/52 ft impacts are not current damage reports. Original text has Alabam and East Selmont spellings; raw bytes are unchanged and public prose avoids the typo.
7. No historic gauge datum or complete numeric moderate/major thresholds are supplied. Categories come from the 2020 bulletin. Later metadata is not backdated.
8. The old quiet November 2026 snapshot, 19 ft observation, missing-forecast task, 61.8 ft gauge zero and 80.8 ft elevation calculation have been removed from active evidence and reference outputs.
9. Research-only approved USGS historical data contain 36 hourly values. At 09:00 UTC March 6 they show 46.00 ft; the contemporary NWS bulletin reports 46.1 ft. The 0.10 ft difference is unresolved. Rounding, feed differences and revision history are possible hypotheses, not proven causes. The as-issued NWS value controls this replay.
10. Later NWS annual-review outcomes and regional rainfall corroborate the event but cannot supply local pre-cutoff rainfall or hindsight to the reference.
11. The 2021 USACE announcement describes a later recommended response plan. It validates the local task class but does not prove a plan existed or was implemented in 2020.
12. Direct USACE page fetch/open returned HTTP 403. Full indexed text was inspected; the saved JSON is a labeled researcher paraphrase, not original government HTML.
13. A candidate Alabama EMA Dallas County plan URL returned 404 and a candidate full USACE report returned 403; neither is evidence. A March 2020 NWS storm-data PDF did not contain the needed Selma entry and was not used to substantiate this event.
14. The 96-hour window crosses the March 8 DST transition: 5 a.m. CST March 6 to 6 a.m. CDT March 10.
15. Property inundation, hospital BFE/elevation comparison, route closures, shelter activation and evacuation orders are not established by this packet.
16. No actual FLAI run has occurred. Reference validation does not measure platform performance.
""")
text="# Why this Selma case is realistic, and what the research found\n\n"+research["real_event"]+"\n\n"+research["realism_assessment"]+"\n\n## Operational user and decision\n\n"+research["operational_user"]+"\n\n## Evidence-based reasons\n\n"
for x in research["why_realistic"]:
    text+="### "+x["reason"]+"\n\n"+x["evidence"]+" ["+", ".join(x["source_ids"])+"]\n\nTask connection: "+x["task_connection"]+"\n\n"
text+="## Research findings and reference consequences\n\n"
for x in research["findings"]:
    text+="- "+x["finding"]+" ["+", ".join(x["source_ids"])+"] "+x["reference_consequence"]+"\n"
text+="\n## Timeline and availability\n\n"
for x in research["timeline"]:
    text+="- "+x["time_utc"]+" | "+x["availability"]+" | "+x["event"]+" ["+", ".join(x["source_ids"])+"]\n"
text+="\n## Data readiness\n\n"
for x in research["data_readiness"]:
    text+="### "+x["dataset"]+"\n\nProvider: "+x["provider"]+". Format: "+x["format"]+".\n\nAvailability: "+x["availability"]+". Local: "+x["local_path"]+".\n\nSupports: "+x["supports"]+"\n\nLimits: "+x["limits"]+"\n\n"
text+="## Seven stages grounded in the real task\n\n"
for x in research["seven_stage_mapping"]:
    text+=f"{x['stage']}. {x['real_task']} Reference: {x['reference_artifact']}. [{', '.join(x['source_ids'])}]\n"
text+="\n## Selection tradeoff\n\n"+research["selection_tradeoff"]+"\n\n## Source register\n\n"
for s in research_sources:
    text+=f"### {s['id']}: {s['title']}\n\n[{s['title']}]({s['url']})\n\n- Issued/published: {s['published_or_issued']}\n- Retrieved: {s['retrieved_utc']}\n- Local capture: {s['local_path']}\n- Role: {s['role']}\n\n{s['notes']}\n\n"
put("docs/REALISM_AND_RESEARCH.md",text)
put("docs/REVISION_NOTES.md","""# Revision 2: real flood-warning scenario

Version 2.0-real-events. Prepared November 24, 2026.

The earlier real but quiet November snapshot has been replaced with original NWS Birmingham products from Selma's March 2020 flood. The stronger operational trigger is an active warning with minor flooding occurring and moderate flooding forecast.

All seven reference stages, task, assertions, evidence, story, claims, visual plan, infographic payload, source register and explanations have been synchronized. The old snapshot numbers, empty-forecast interpretation and datum calculation are no longer active.

Three original products issued before the March 6 cutoff preserve observations, forecasts and conditional impacts. The exact 96-hour window correctly crosses CST to CDT. Later NWS event corroboration, approved USGS historical data and USACE planning context are research-only.

The research now states why the task is realistic, which parts are authored, how government findings affect the reference, what files are easy to retrieve, the unresolved NWS/USGS difference and the USACE direct-access limitation.

Stage 6 plans separate observation/forecast visuals and visible impact/property limits. Stage 7 requires actual-pixel review. The parent evaluation package renders the final infographic/PDF, packages solver inputs and audits the full materials.

Actual FLAI outputs remain pending. No platform result or performance score has been fabricated.
""")
put("README.md","""# Case 4: Selma's actual March 2020 river flood

Version 2.0-real-events replaces the quiet November snapshot with a documented active NWS Flood Warning.

case_4_step_by_step.pdf introduces the real event, research, seven reference stages and pending FLAI comparison. docs/REALISM_AND_RESEARCH.md explains why this task is realistic, governmental findings, source links, data readiness and limitations. task/instruction.md is the scored prompt.

The historical decision is 5 a.m. CST March 6, 2020; the 96-hour window ends 6 a.m. CDT March 10. Three original NWS products give 46.1 ft observed, 45 ft flood stage, minor flooding occurring and near 51.5 ft/moderate flooding forecast with possible additional rises. Individual property safety is not established.

Deploy only task/ and evidence/. Keep research/, reference/, assertions.json, authoring/ and answer keys evaluator-only. IEM is the university archive host of official NWS text. Later government sources corroborate the event and operational task class without entering the historical solver packet.

build_case.py rebuilds extracts and written reference materials from local frozen bytes, without network access or FLAI execution. The shared parent builder renders images/PDFs and packages inputs. Actual FLAI results are NOT RUN until saved outputs are supplied.
""")
put("results/evaluation.json",{"case_id":"case_4","case_version":VERSION,"status":"NOT_RUN","overall_score":None,"stage_scores":None,"notes":["No saved FLAI output has been supplied; reference validation is not measured platform performance."]})
with (ROOT/"evidence/MANIFEST.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(sources[0]));w.writeheader();w.writerows(sources)
put("evidence/SHA256SUMS","\n".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+str(p.relative_to(ROOT/"evidence")) for p in sorted((ROOT/"evidence").rglob("*")) if p.is_file() and p.name!="SHA256SUMS")+"\n")
print(json.dumps({"case_id":"case_4","version":VERSION,"sources":len(sources),"research_sources":len(research_sources),"assertions":len(assertions),"story_words":len(story.split()),"window_hours":96},indent=2))
