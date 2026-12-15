# Seat map / revision 3

Westferry Load Exchange · Thrumwell Research · continuity desk

The first two maps used a device serial as the key. We ran out of serials
when people started handing the devices back. The third map uses a place.

| Sheet | Contents |
| --- | --- |
| [placements.json](placements.json) | Nightly allocation by hall and address |
| [pods.tf](pods.tf) | What the allocator actually schedules |
| [change of use](change-of-use.md) | Why two copies of each answer are required |

### Check a place

```sh
python3 lookup.py AMS-6 C17
python3 lookup.py AMS-6 B04
python3 -m unittest -v
```

The Python reader is offline. The Terraform file describes the same
map using locals and outputs only. It has no provider or resources.

### Manual returns / Amsterdam

[Two corrections to the customer report](incidents.md)

The pink copies have been removed from the current register. Each has a
different word printed at the bottom. Find the right one in
[the carbon-copy archive](https://github.com/nielslindor/seat-map-r3/tree/carbon-copy/returns) and carry it back to
[Westferry](https://westferry.nielslinden.chatgpt.site/). Use the hall and address on the copy.

<details>
<summary>The binder won’t open</summary>

[Jeff’s copy · AMS-6 / C17](https://github.com/nielslindor/seat-map-r3/blob/carbon-copy/returns/C17.md)  
[Bea’s copy · AMS-6 / B04](https://github.com/nielslindor/seat-map-r3/blob/carbon-copy/returns/B04.md)

</details>


---

<sub>Thrumwell • interactive fiction and satire. All names, incidents and deployments in this story are fictional. No affiliation with any AI provider.</sub>
