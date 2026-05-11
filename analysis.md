1. Why can't 2850 fit in one byte?
Ans. A byte has 8 bits. Each bit is either 0 or 1, so the maximum combinations are 2⁸ = 256, meaning values 0 to 255 only. 2850 is bigger than 255, so it simply doesn't fit. It needs 12 bits minimum, which means two bytes are required.

2. For value = 2850, show step-by-step what “value >> 8” and “value & 0xFF” give you.
Ans. 2850 in binary = 0000 1011 0010 0010,"value >> 8"- Shift all bits 8 places to the right mean 0000 1011 0010 0010  becomes  0000 0000 0000 1011 = 11(High byte), 0xFF means 11111111 in binary Using value & 0xFF keeps only the last 8 bits- 00100010 = 34(low byte).

3. Explain what “(high << 8) | low” do during decoding. How do they reverse what encode() did?
Ans. high << 8 shifts the high byte back to its original position. Then the OR operator combines it with the low byte. This rebuilds the original number from the two split bytes.

4. What is the difference between a running average of the last 10 values and the total average of all values so far? Why does it matter for live data?
Ans. A running average only uses the latest 10 values, so it reacts quickly to recent changes. The overall average uses all values from the start. Running averages are more useful in live systems because they show current trends faster.

5. Why use queue.Queue between threads instead of a plain Python list?
Ans. A plain list isn't thread-safe. If two threads read and write simultaneously, data gets corrupted. queue.Queue has built-in locking, so only one thread touches it at a time. 