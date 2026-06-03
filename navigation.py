class NavigationEngine:

    def analyze_scene(self, results, frame_width):

        result = results[0]

        boxes = result.boxes

        names = result.names

        messages = []

        detected = set()

        for box in boxes:

            cls_id = int(box.cls[0])

            obj_name = names[cls_id]

            # Bounding box coordinates
            x1, y1, x2, y2 = box.xyxy[0]

            center_x = (x1 + x2) / 2

            # Determine direction
            if center_x < frame_width / 3:

                direction = "left"

            elif center_x > 2 * frame_width / 3:

                direction = "right"

            else:

                direction = "ahead"

            # Avoid duplicate messages
            unique_key = f"{obj_name}_{direction}"

            if unique_key not in detected:

                detected.add(unique_key)

                # Navigation-focused messages
                if obj_name in ["person", "chair", "table", "car"]:

                    messages.append(
                        f"Obstacle {direction}: {obj_name}"
                    )

                elif obj_name == "door":

                    messages.append(
                        f"Door detected on the {direction}"
                    )

                elif obj_name == "stairs":

                    messages.append(
                        f"Warning stairs {direction}"
                    )

        return messages