#!/bin/bash
cat << 'APP' > src/user/apps/ts_layout.h.patch
<<<<<<< SEARCH
        /* Build fake token for CSS matching */
        fake_tok.tag_name = tag;
        fake_tok.tag_name_len = tag_len;
        fake_tok.attr_count = 0;
        {
            int i;
            for (i = 0; i < dn->attr_count && i < 16; i++) {
                fake_tok.attrs[i].name = dn->attrs[i].name;
                fake_tok.attrs[i].name_len = strlen(dn->attrs[i].name);
                fake_tok.attrs[i].value = dn->attrs[i].value;
                fake_tok.attrs[i].value_len = strlen(dn->attrs[i].value);
                fake_tok.attr_count++;
            }
        }
=======
        /* Build fake token for CSS matching */
        fake_tok.tag_name = tag;
        fake_tok.tag_name_len = tag_len;
        fake_tok.attr_count = 0;
        {
            int i;
            for (i = 0; i < dn->attr_count && i < 16; i++) {
                fake_tok.attrs[i].name = dn->attrs[i].name;
                fake_tok.attrs[i].name_len = strlen(dn->attrs[i].name);
                fake_tok.attrs[i].value = dn->attrs[i].value;
                fake_tok.attrs[i].value_len = strlen(dn->attrs[i].value);
                fake_tok.attr_count++;
            }
        }
>>>>>>> REPLACE
APP
