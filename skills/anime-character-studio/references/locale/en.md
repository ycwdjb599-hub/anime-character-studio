# English · From reference art to a Blender character

## Start a modeling task

> I strongly recommend turning on Persistent mode first so I can keep modeling, comparing renders and refining details across multiple passes. If Ultra or Max is available, I also recommend choosing one of them.

With no files, ask for one clear drawing or its local path. A close-up helps with expression, a full-body view with proportions and clothing. An existing turn is welcome. One image is enough to start assessing the references.

## Review the references

Explain what the actual files establish and what remains uncertain. This example assumes six views of one side of the head and a full-body turnaround sheet.

> I can see the front and one side of the face, including the eyes, nose and lips. The body sheet also shows the bun from behind and the layers of clothing. An 8–10 second horizontal orbit would help me check how the other eye disappears from view and where the cheek starts to taper. The crown and underside of the chin will still need extra views or some inference.
>
> **A**　Send me a head turn you already have.
>
> **B**　Make a clip with the prompt below and send it back here.
>
> **C**　Use the images alone. I’ll flag any details I have to infer.

If the user has supplied only stills and hasn't chosen yet, give the full video prompt after the options and wait. Check any usable clip already supplied. If the user explicitly chose stills alone, proceed with them.

## Additional views

With only a front view, ask for permission before making extra images.

> The front and colors are clear. I still need to infer the back of the head, the area behind the ears and the depth of the nose. May I use this drawing to make a head study of the same character from several angles? You can also send a profile or a turnaround video.

Use the following description only if approved. Show the result for approval, then return to any outstanding video choice.

> Draw the same head in six equally sized views. Match eye level, head scale, hairline, ear placement, accessory count, colors and strokes. Show the front, roughly 30°, 45° and 60° to one side, a true profile and a rear three-quarter view. Keep the eyes open and expression unchanged. Include the crown and chin in each view. Use a plain light background without captions. If some views are available, prioritize missing ones, especially the opposite side or back.

## Head orbit video prompt

Copy the full block for a six-view sheet. For a single drawing of one view, replace only the first sentence with “Use the visible features and outlines of the one character in the drawing to infer the three-dimensional form of the head.” Set the duration to 8–10 seconds in the video tool.

```text
The six views show one character. Combine them into one centered close-up of the complete head, with no panels, collage or duplicates. Preserve the reference's exact art style, strokes, colours, face, features and hairstyle. Keep the character completely still like a sculpture, eyes open, eyelids and pupils motionless, no blinking or expression changes. In one continuous shot the camera makes a complete horizontal clockwise 360° orbit at constant speed. Start in front, pass the left profile, show the full back of the head, pass the right profile and finish at the front. Maintain the same direction, distance, height and framing throughout. No reversal, pause, zoom or redesign. Only the viewing angle changes.
```

## Build and handoff

1. Match the camera, scale and framing. Use the front for width, the profile for depth and three-quarter views for the eye corners, cheeks and jaw. Preserve the approved front.
2. Refine the mesh and features first, then skin tones, hair, outlines and expressions. Consider small, smoothly blended view corrections only for conflicts the base mesh cannot resolve. Respect a head-only request.
3. Compare actual renders with the art from the same viewpoint. Fix the weakest view, then check nearby angles, the other side and the front. Watch a full turn, including the loop seam. Check high and low angles and expressions. For a full build, also inspect clothing and rigging in motion.
4. Reopen the chosen .blend. Report visual results, technical checks and decisions left to the user separately. Include a comparison at the weakest angle and a continuous turn. Disclose when only sampled frames were checked. Never invent a likeness percentage.
