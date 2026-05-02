# Use Cases

RF-DETR is developed by Roboflow. This document describes practical workflow examples around RF-DETR for aerial monitoring.

## Tree counting

Problem: Estimate tree counts or visible canopy objects from drone imagery.

Input: Drone images or videos over forests, orchards, parks, or managed land.

Detection targets: Trees, canopy centers, stumps, rows, or other domain-specific labels depending on the trained model.

Output: Annotated media, counts by label, and JSON summaries.

Business value: Forestry analytics, orchard inventory, replanting audits, and land management review.

Limitations: Dense canopy overlap, seasonal variation, shadows, flight height, and weak labels can reduce count quality.

## Traffic monitoring

Problem: Count and review vehicle movement in intersections, roads, yards, or parking areas.

Input: Fixed camera footage, drone footage, or short survey videos.

Detection targets: Cars, trucks, buses, motorcycles, bicycles, pedestrians, or lane-specific objects.

Output: Vehicle counts, annotated frames/video, and object summaries.

Business value: Road planning, traffic studies, city analysis, parking review, and logistics operations.

Limitations: This starter kit does not include zone-based counting, speed estimation, or production-grade tracking.

## Football tracking

Problem: Detect players and basic movement in match or training footage.

Input: Broadcast video, tactical camera footage, or drone footage where allowed.

Detection targets: Players, goalkeepers, referees, ball, field markings, or team-specific labels if the model is trained for them.

Output: Annotated video, player detections, temporary IDs, and frame-level counts.

Business value: Sports analytics, training review, tactical analysis, and highlight workflows.

Limitations: Player identity, ball tracking, team assignment, occlusion handling, and camera calibration require specialized logic.

## Solar panel inspection

Problem: Detect visible solar farm components and possible regions for maintenance review.

Input: Drone imagery or inspection footage over solar farms.

Detection targets: Panels, strings, rows, visible damage, debris, mounting structures, or thermal anomaly proxies when supported by the data.

Output: Annotated media, component counts, and inspection review JSON.

Business value: Maintenance triage, asset review, inspection documentation, and field crew planning.

Limitations: True fault diagnosis may require thermal imagery, electrical data, expert review, and a trained model for the target defect classes.

## Warehouse inspection

Problem: Count and monitor objects in warehouses, yards, loading areas, or storage lots.

Input: Aerial, elevated, indoor, or yard footage.

Detection targets: Pallets, boxes, containers, vehicles, racks, equipment, or custom inventory classes.

Output: Object counts, annotated images/video, and JSON reports.

Business value: Inventory checks, yard monitoring, operations review, and exception triage.

Limitations: Label definitions, occlusion, lighting changes, and inventory reconciliation rules must be adapted to the site.

## Power line inspection

Problem: Detect visible infrastructure components in drone inspection media.

Input: Drone footage or images along power lines, poles, substations, or related infrastructure.

Detection targets: Poles, towers, cables, insulators, connectors, vegetation encroachment, or visible damage classes.

Output: Annotated media, component detections, counts, and review reports.

Business value: Infrastructure review, maintenance planning, inspection documentation, and risk triage.

Limitations: Operational inspection requires domain validation, safety procedures, geospatial context, and expert review.

