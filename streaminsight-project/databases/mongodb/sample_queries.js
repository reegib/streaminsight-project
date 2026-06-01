use streaminsight

// 1. Count all raw events
db.raw_events.countDocuments()

// 2. Find rating events
db.raw_events.find({ event_type: "rate" })

// 3. Count events by type
db.raw_events.aggregate([
  { $group: { _id: "$event_type", total: { $sum: 1 } } },
  { $sort: { total: -1 } }
])

// 4. Find events from mobile devices
db.raw_events.find({ device_type: "mobile" })

// 5. Average watch time by genre
db.raw_events.aggregate([
  { $match: { watch_time_minutes: { $ne: null } } },
  { $group: { _id: "$genre", avg_watch_time: { $avg: "$watch_time_minutes" } } },
  { $sort: { avg_watch_time: -1 } }
])
