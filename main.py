# Office one-liner: generate an office joke and save it to entry.txt
# Revision note: joke content remains unchanged
import os

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

joke = "I asked for one extra day on the deadline. They scheduled a meeting to discuss whether the deadline felt supported."
with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(joke)