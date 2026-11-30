# How to display and name Unit IDs on a Uniden scanner

A Unit ID (UID) identifies the radio transmitting on a P25 system. The talkgroup ID (TGID) identifies the group that carries the conversation. When multiple radios take turns on the same talkgroup, the talkgroup stays the same and the UID can change with each transmission.

This guide assumes you already receive Victoria’s RMR or MMR network on your scanner. Use the [radio ID directory](../README.md#victorian-emergency-services-radio-ids) to look up a UID and give it a name in your scanner.

## 1. Show the transmitting radio’s UID

### USDS100 and SDS100

1. Press **Menu** and go to **Display Options → Customize**.
2. Choose the trunked layout you use, **Set Detail Trunk** or **Set Simple Trunk**. While holding on a channel, **Func + DISP** switches between Simple and Detail.
3. Highlight an editable field, choose **Item**, and assign **Unit ID** to display the number. Assign **Unit ID Name** to another field if you want to see the saved name too. Available field choices depend on the layout and field size.
4. Return to scanning and watch for the UID during an active transmission.

### UBCD436-PT and UBCD536-PT

1. Go to **Menu → Display Options → Disp. Unit ID** and set it to **On**. On the UBCD436-PT, the UID shares the display space normally used for the service type.
2. Under **Display Options → Set ID Format (MOT/P25)**, choose **Decimal Format** so the numbers match the directory.
3. Return to scanning and watch for the UID during an active transmission.

## 2. Give a UID a name

For a single entry, you can program the name directly on the scanner.

1. Go to **Menu → Manage Favorites** and select the Favorites List you scan.
2. Choose **Review/Edit System** and select the P25 system where you heard the radio, such as RMR or MMR.
3. Choose **Edit Unit ID** or **Edit Unit IDs**, then **New Unit ID**.
4. Enter the number from the directory and press **E/yes**. Under **Edit Name**, enter the label you want and press **E/yes** to save it.
5. Resume scanning the same system and check the display when that UID next transmits.

For example, if you see **3230980**, the directory lists it as **CFA-Acheron Tanker**. You could save a shorter label such as **Acheron Tanker** to fit your display.

## Adding several names with Sentinel

1. Connect your scanner in **Mass Storage** mode. In the Sentinel version for your model, use **Scanner → Read from Scanner** to bring in your current programming.
2. Open the Favorites List editor and select your RMR or MMR system. Open the system’s **Unit IDs** tab.
3. Enter each number and its display name in the Unit IDs grid, then save the Favorites List.
4. Use **Scanner → Write to Scanner** and check the updated list on the scanner.

## If the name doesn’t appear

- **The number appears but the name is missing.** Check that the saved UID matches the received number and is stored under the exact Favorites List system you’re scanning. On the USDS100 or SDS100, check that the active layout has a **Unit ID Name** field.
- **The number looks different from the directory.** Check the P25 ID format and use decimal where the scanner offers that option.
- **You can see the talkgroup but no UID.** Check the UID display setting or layout, then watch during an active transmission for the scanner to decode the transmitting radio’s ID.

[Back to the radio ID directory](../README.md)

## References

- [Uniden Australia USDS100 owner’s manual](https://uniden.com.au/wp-content/uploads/OM_USDS_100.pdf)
- [Uniden Australia UBCD436-PT and UBCD536-PT owner’s manual](https://uniden.com.au/wp-content/uploads/2017/06/UBCD_436_PT_OM.pdf)
- [Uniden SDS100 owner’s manual](https://uniden.info/download/ompdf/SDS100om.pdf)
