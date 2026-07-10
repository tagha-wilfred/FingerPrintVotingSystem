import cv2
import numpy as np

class CFP:
    def compare_fingerprints(self, fingerprint1, fingerprint2):
        # 1. Load the fingerprint images
        img1 = fingerprint1

        img2 = fingerprint2

        # 2. Use SIFT to extract keypoints and descriptors from the images
        sift = cv2.SIFT_create()
        kp1, des1 = sift.detectAndCompute(img1, None)
        kp2, des2 = sift.detectAndCompute(img2, None)

        # 3. Use FLANN-based matcher to match the keypoints
        FLANN_INDEX_KDTREE = 1
        index_params = dict(algorithm=FLANN_INDEX_KDTREE, trees=5)
        search_params = dict(checks=50)
        flann = cv2.FlannBasedMatcher(index_params, search_params)
        matches = flann.knnMatch(des1, des2, k=2)

        # 4. Apply ratio test to filter out good matches
        good_matches = []
        for m, n in matches:
            if m.distance < 0.7 * n.distance:
                good_matches.append(m)

        # 5. Calculate the similarity score
        similarity_score = len(good_matches) / min(len(kp1), len(kp2))

        return similarity_score