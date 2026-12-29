---
titulo: "Posting images in the Bogleheads forum"
fonte: "https://www.bogleheads.org/wiki/Posting_images_in_the_Bogleheads_forum"
revisado_em: "2026-04-12"
licenca: "CC BY-SA 4.0"
uso_no_brasil: "nao"
categorias: ["faq", "the bogleheads"]
---

# Posting images in the Bogleheads forum

> **Arquivo:** conteúdo específico de outro país ou sem uso direto no Brasil. Não aplique a residente no Brasil.

The Bogleheads forum doesn’t offer any options for adding images to posts. **Posting images in the Bogleheads forum** is a rough-and-ready guide to how to do it. Unfortunately, exact step-by-step details depend on what platform you are using (Windows, Mac, Linux), what browser you are using (Chrome, Firefox, IE, Safari), and what image-editing tools you have available, so this article can only suggest the general approach; you must fill in the details.

First, determine if the image is copyrighted. Uses which violate the image's copyright policy are not permitted in the forum.

## If the image is already on a Web page

If you see an image that is already on a Web page and is a reasonable size, that means it has a URL ― a "web address." If you have the web address for an image, you can post it in the forum by surrounding the URL with \[img\] tags.

For example, in Safari and Chrome you can right-click on the Bogleheads' wiki "compass" logo above and choose "Copy image address." That places this URL into the clipboard. Although you do not see it, the clipboard now contains the URL:

  
https://www.bogleheads.org/w/images/BogleheadsSiteLogo.svg

Now click the "Img" button in a post and paste the image URL, so that the edit box shows:

  
\[img\]https://www.bogleheads.org/w/images/BogleheadsSiteLogo.svg\[/img\]

This is what will appear when the post is viewed:

  

## If the image seems to be on a Web page, but you cannot seem to get a URL for it, or your URL does not work

Sometimes an image really is just a static URL with a fixed address, but the URL contains characters within it that puzzle the Forum software. In this case, it may be worth using a "URL-shortening" site such as [TinyURL](http://www.tinyurl.com). In this case, you are using it not because it shortens the URL, but because it produces simple URLs that do not contain any punctuation except forward slashes.

Unfortunately, not all of the pictures you see on Web pages are "static" images with fixed URL addresses. Sometimes a site uses JavaScript and produces a URL that does not work inside an \[img\] tag. Or a PDF file displayed inline inside the browser. In this case, you cannot just post a URL for the image. Instead, you might begin by taking a "screen shot," capturing the actual image on the screen.

On the Mac, you can capture a portion of the screen by pressing and then release these three keys together: Shift, Command, and 4. The pointer turns into a crosshair.[^1]

On a Windows machine, take a snapshot to copy words or images from all or part of your PC screen using the Snipping Tool.[^2] You can also press the keys \<Alt\> PRT SCN will capture the image of the current window into the clipboard. You can then open the Paint utility, paste the screen image in, and use Paint to crop it to size. There are also numerous public domain and shareware tools, cost-free or inexpensive, that make the task easier. Photo editing software, including ones that were bundled with your computer or your digital camera, can crop and scale, and may be a good choice if you are already familiar and comfortable with it.

## Capturing a screenshot using Windows

The links below cover Windows 7, 8.1, 10, and 11. Details may differ in other versions.

- [Use Snipping Tool to capture screenshots](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b)
- [Open Snipping Tool and take a screenshot](https://support.microsoft.com/en-us/windows/open-snipping-tool-and-take-a-screenshot-a35ac9ff-4a58-24c9-3253-f12bac9f9d44)

Once captured, save the screenshot to a file. File type PNG usually works well. Upload the file to an image hosting site as described [below](#Placing_the_image_into_a_forum_post).

## If the image needs editing

Many images will need simple editing. Images posted to the Bogleheads forum, for example, probably should be less than about 640 pixels wide or they create annoying effects for people with smaller screens. So you need to have a tool that does simple cropping and scaling, and it is helpful to have simple editing tools for drawing arrows or circles or text. Choosing a tool is beyond the scope of this article, except to say that for Bogleheads posting purposes you might consider using [OpenOffice](http://www.openoffice.org/) (or more recently [LibreOffice](http://www.libreoffice.org/)) "Presentation" freeware program.

"Presentation" is the equivalent of Microsoft's PowerPoint and is very good for drawing arrows and circles. You can easily paste your image into a slide, edit, then convert to bitmap and Save Picture as a PNG (Portable Network Graphics) file.

When you have finished editing, upload the file to an image hosting site as described [below](#Placing_the_image_into_a_forum_post).

## Placing the image into a forum post

**Warning:** Photobucket has changed their [Terms of Use](http://photobucket.com/terms). The free account does not allow any image linking or 3rd party image hosting. [tinypic](http://www.tinypic.com) is owned by Photobucket.

### Postimage

A free image hosting site is [Postimage](https://postimages.org/). No sign-up is required and you can select resizing options.

After uploading, select the second option "Direct link". Paste the link into your forum post and surround it with the "Insert image" BBCode.[^3]

### Google Drive

Google Drive can display an image inside a forum post.[^4][^5]

1.  Upload an image to Google Drive and get a sharable link
2.  Modify the URL to a form of `[img]https://lh3.googleusercontent.com/d/ABC123[/img]` and place this code into your forum post.

For example, to place [:File:Calculator.png](https://www.bogleheads.org/wiki/:File:Calculator.png) inside a forum post, upload the file to Google Drive and get a shareable link.

  
`https://drive.google.com/file/d/0B8VSNcUR-B6IOHRXbFc1MWQzN1E/view?usp=sharing`

1\. Copy the file ID, which is this part:

  
`0B8VSNcUR-B6IOHRXbFc1MWQzN1E` (will be different for each image)

2\. Paste the file ID into the code as shown here:

  
`[img]https://lh3.googleusercontent.com/d/(insert file ID here)[/img]`

3 Put the resulting code into your forum post.

  
`[img]https://lh3.googleusercontent.com/d/0B8VSNcUR-B6IOHRXbFc1MWQzN1E[/img]`

The working example is in this [Re: \[Wiki\] Posting images in the Bogleheads forum](https://www.bogleheads.org/forum/viewtopic.php?p=5670209).

#### Privacy concerns

A file shared using the "Anyone with a link can view" method is visible everywhere the link is used. Not just in the forum, but in other websites or emails that you post this link to. The links can be passed multiple times, so you really do not know where your image (or any shared file) is used.

There is a privacy concern, but only when you are logged into a Google account. The issue is that the name of the file's owner is visible from the sharable link (the link that starts with https://drive.google.com). Click on the vertical ellipse --\> Details --\> Sharing.

This information is *not* visible when using the file ID method as described above. The owner's name is only visible when the person who accesses the link is logged into a Google account.

If this is a concern, please do not remove the image. Forum members depend on this information.

Instead, change the name on your Google account to be anonymous. See [Change your Google Account picture, name & other info](https://support.google.com/accounts/answer/27442). Single characters are allowed, so you can use your initials for your first and last name, for example.

You will have peace-of-mind knowing that your real name is not visible, regardless of where the file resides or who views your file.

## Creating an avatar

Avatars are limited to 100 pixels square and may not contain animation. Be aware that it may take some trial and error to find or create an image that small and looks good.

Tip: Try to find an avatar that is already 100×100px, as reducing from a larger size may result in a blurry image.

- Find or create an image you want to use as an avatar.
- Select one of many available free avatar resizing websites, such as those found in a [Google Search](https://www.google.com/search?q=avatar+resize). [Picasion](http://picasion.com/resize-image/) is one recommendation.[^6]
- In the Bogleheads forum: User control panel, Profile, Edit avatar, Upload from your machine.

## See also

- [Posting FAQ for the Bogleheads® forum](posting-faq-for-the-bogleheads-forum.md)

## External links

- [Photobucket alternatives for third-party hosted images](https://www.ghacks.net/2017/07/02/photobucket-alternatives-for-third-party/) - gHacks Technology News, Martin Brinkmann, July 2, 2017.
- [Photobucket alternatives...](https://www.bleepingcomputer.com/forums/t/650637/photobucket-alternatives/) - BleepingComputer.com\] forum post, July 3, 2017.

[^1]: [Take a screenshot on Mac](https://support.apple.com/en-us/102646), Apple, March 27, 2026

[^2]: [Use Snipping Tool to capture screenshots](https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b), Microsoft Support

[^3]: [Re: How can I attach pictures in posts?](https://www.bogleheads.org/forum/viewtopic.php?p=4564733)

[^4]: Uddin Imam, [Embed Or Display Image to HTML page from Google Drive](https://dev.to/imamcu07/embed-or-display-image-to-html-page-from-google-drive-3ign), October 3, 2019

[^5]: The Firefox browser may block Google drive images due to 3rd-party cookies. Because of this, the method was changed from the earlier `[img]https://drive.google.com/uc?export=download&id=ABC123[/img]` format. The new format does not have this issue. A detailed explanation is here: [Enhanced Tracking Protection in Firefox for desktop](https://support.mozilla.org/en-US/kb/enhanced-tracking-protection-firefox-desktop#firefox:win10:fx84), viewed December 19, 2020.

[^6]: [Re: To Avatar or not to Avatar . . how did you choose or not choose?](https://www.bogleheads.org/forum/viewtopic.php?p=3596762)
