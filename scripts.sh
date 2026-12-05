AOC="$HOME/Documents/code/advent-of-code"
AOC_COOKIE=$(cat "$AOC/.session" 2>/dev/null)

function aoc-load () {
  local year day day_folder input_file

  if [ "$#" -ge 2 ]
  then
    year=$1
    day=$2
  else
    year=$(date +%Y)
    day=$(date +%d)
  fi

  day=$((10#$day))
  day_folder="$AOC/$year/day$(printf "%02d" "$day")"
  input_file="$day_folder/day$(printf "%02d" "$day")_input.txt"

  mkdir -p "$day_folder"
  curl --fail --show-error --cookie "session=$AOC_COOKIE" \
    "https://adventofcode.com/$year/day/$day/input" \
    --output "$input_file"
}